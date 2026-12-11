#!/usr/bin/env python3
"""Compare infra-pkg recipes with their upstream release channels (read-only)."""

import argparse
from concurrent.futures import ThreadPoolExecutor, as_completed
from dataclasses import dataclass
from email.parser import Parser
import gzip
import hashlib
import json
import os
from pathlib import Path
import re
import subprocess
import sys
import tarfile
from threading import Event
import tomllib

from packaging.version import InvalidVersion, Version

ROOT = Path(__file__).resolve().parents[1]
GRAFANA = "https://grafana.com/api"
CRATE = "https://index.crates.io/ca/rg/cargo-pgrx"
OFFICIAL = {
    "claude-code": "https://downloads.claude.ai/claude-code/apt/latest/dists/latest/main/binary-amd64/Packages.gz",
    "code": "https://update.code.visualstudio.com/api/releases/stable",
    "garage": "https://garagehq.deuxfleurs.fr/_releases.json",
    "golang": "https://go.dev/dl/?mode=json",
    "grafana": GRAFANA + "/grafana/versions/stable",
    "kafka": "https://downloads.apache.org/kafka/",
    "magpie-cli": "https://usemagpie.ai/api/latest?channel=stable",
    "nodejs": "https://nodejs.org/dist/index.json",
    "wg": "https://git.zx2c4.com/wireguard-tools/refs/tags",
    "rust-toolchain": "https://static.rust-lang.org/dist/channel-rust-stable.toml",
}
ALIASES = {"claude": "claude-code", "orca": "orca-ide", "t3-code": "t3code", "tofu": "opentofu",
           "vmutils": "victoria-metrics", "victoria-metrics-cluster": "victoria-metrics",
           "vlagent": "victoria-logs", "vlogscli": "victoria-logs", "pg_exporter": "pg-exporter",
           "ivorysql5": "ivorysql", "ivorysql-5": "ivorysql",
           "ivorysql6": "ivorysql", "ivorysql-6": "ivorysql"}
BATCH = 16
FIELDS = "tagName url publishedAt isDraft isPrerelease"
PROJECT = """{
  latestRelease { FIELDS }
  releases(first:25, orderBy:{field:CREATED_AT, direction:DESC}) { nodes { FIELDS } }
  refs(refPrefix:"refs/tags/", first:8, orderBy:{field:TAG_COMMIT_DATE, direction:DESC}) { nodes { name } }
}""".replace("FIELDS", FIELDS)


@dataclass(frozen=True)
class Check:
    package: str
    current: str
    source: str
    component: str = ""
    policy: str = ""


def checks(name, path):
    text = path.read_text()
    values = {k: v.strip("'\"") for k, v in re.findall(r"^(\w+)[ \t]*[:?]?=[ \t]*([^\s#]+)", text, re.M)}
    current = next((values[k] for k in ("VERSION", "VERSION1", "VERSION2") if k in values), None)
    if not current:
        raise ValueError(f"missing version in {path}")
    if name == "grafana-plugins":
        yield Check(name, current, "", policy="curated")
        archive = ROOT / "tarball" / values["FILENAME"].replace("$(VERSION)", current)
        with archive.open("rb") as stream:
            if hashlib.file_digest(stream, "sha256").hexdigest() != values["SHA256"]:
                raise ValueError(f"checksum mismatch: {archive}")
        with tarfile.open(archive, "r|*") as bundle:
            plugins = [json.load(bundle.extractfile(m)) for m in bundle
                       if m.isfile() and re.fullmatch(r"(?:\./)?plugins/[^/]+/plugin\.json", m.name)]
        if not plugins or len({p["id"] for p in plugins}) != len(plugins):
            raise ValueError("empty bundle or duplicate plugin ID")
        for p in plugins:
            yield Check(name, p["info"]["version"], GRAFANA + "/plugins/" + p["id"], p["id"])
        return
    if name.startswith("cargo-pgrx-"):
        yield Check(name, current, CRATE, policy="slot")
        return
    if name in OFFICIAL:
        if name == "claude-code":
            current = values["DEB_FILE_amd64"].split("_")[1]
        yield Check(name, current, OFFICIAL[name])
        return
    repo = next((values[k] for k in ("REPONAME", "REPONAME1", "REPONAME2") if k in values), None)
    if not repo:
        match = re.search(r"https://github\.com/([\w.-]+/[\w.-]+)", text)
        repo = match[1] if match else ""
    if not re.fullmatch(r"[\w.-]+/[\w.-]+", repo):
        raise ValueError("unknown upstream in Makefile")
    if "UPSTREAM_REV" in values:
        current += "+k3s" + values["UPSTREAM_REV"]
    policy = ""
    if "LOCKED_VERSION" in values:
        if current != values["LOCKED_VERSION"]:
            raise ValueError("recipe violates LOCKED_VERSION")
        policy = "locked"
    if name in ("promtail", "promscale"):
        yield Check(name, current, f"https://github.com/{repo}/releases/tag/" +
                    ("v" if name == "promtail" else "") + current, policy="frozen")
        return
    yield Check(name, current, repo, policy=policy)
    if name == "timescaledb-tools":
        yield Check(name, values["VERSION2"], values["REPONAME2"], "parallel-copy")


def version_key(value):
    return Version(value.replace("+k3s", "+"))


def tag_version(tag, package):
    if package in ("silo", "mcli", "kes"):
        if re.fullmatch(r"RELEASE\.\d{4}-\d\d-\d\dT\d\d-\d\d-\d\dZ", tag):
            return "".join(re.findall(r"\d+", tag)) + ".0.0"
        return None
    prefix = {"bifrost-http": "transports/v", "codex": "rust-v", "ivorysql": "IvorySQL_"}.get(package, r"(?:v\.?)?")
    pattern = r"\d+(?:\.\d+)+(?:[-+][\w.+-]+)?"
    if package in ("k3s", "k3s-images"):
        pattern = r"\d+\.\d+\.\d+\+k3s\d+"
    match = re.fullmatch(prefix + "(" + pattern + ")", tag)
    if match:
        try:
            version_key(match[1])
            return match[1]
        except InvalidVersion:
            pass
    return None


def github(group, env, limited):
    if limited.is_set():
        return {p: {"error": "GitHub rate limit reached"} for p in group}, None
    fields = []
    for i, project in enumerate(group):
        owner, name = map(json.dumps, project.split("/"))
        fields.append(f"r{i}:repository(owner:{owner},name:{name})" + PROJECT)
    query = "{ rateLimit { cost remaining resetAt } " + " ".join(fields) + " }"
    cmd = ["gh", "api", "--hostname", "github.com", "graphql", "--input", "-"]
    proc = subprocess.run(cmd, input=json.dumps({"query": query}), env=env, capture_output=True,
                          text=True, timeout=65)
    reply = json.loads(proc.stdout or "{}")
    errors = reply.get("errors", [])
    message = "; ".join(e["message"] for e in errors) or proc.stderr.strip() or "empty GitHub response"
    data = reply.get("data") or {}
    quota = data.get("rateLimit") or {}
    if quota.get("remaining") == 0 or re.search(r"rate.?limit|HTTP 429", message, re.I):
        limited.set()
    results = {}
    for i, project in enumerate(group):
        alias = f"r{i}"
        issue = next((e["message"] for e in errors if (e.get("path") or [alias])[0] == alias), None)
        results[project] = data.get(alias) if data.get(alias) and not issue else {"error": issue or message}
    return results, quota


def published(check, project):
    releases = {r["tagName"]: r for r in [project["latestRelease"], *project["releases"]["nodes"]] if r}
    current = version_key(check.current)
    def eligible(tag, any_major=False):
        version = tag_version(tag, check.package)
        if version is None:
            return False
        key = version_key(version)
        if key.is_prerelease and check.package != "pgsync" and not current.is_prerelease:
            return False
        return any_major or check.package != "opencode" or key.major == current.major

    published_tags = [tag for tag, r in releases.items() if eligible(tag, any_major=True) and not r["isDraft"]
                      and (not r["isPrerelease"] or check.package == "pgsync" or current.is_prerelease)]
    candidates = [tag for tag in published_tags if eligible(tag)]
    if not candidates:
        raise ValueError("no eligible release in latest or the 25 recent releases")
    key = lambda tag: version_key(tag_version(tag, check.package))
    tag = max(candidates, key=key)
    best = releases[tag]
    hints = [r["name"] for r in project["refs"]["nodes"] if eligible(r["name"]) and
             r["name"] not in releases and key(r["name"]) > key(tag)]
    result = dict(latest=tag_version(tag, check.package), tag=tag, url=best["url"],
                  published=best["publishedAt"], prerelease=best["isPrerelease"],
                  tag_hint=max(hints, key=key) if hints else None)
    other = max(published_tags, key=key)
    if key(other) > key(tag):
        result["other_channel_tag"] = other
    return result


def catalog(check, raw):
    name = check.package
    url = check.source
    info = {}
    if name == "claude-code":
        packages = map(Parser().parsestr, gzip.decompress(raw).decode().strip().split("\n\n"))
        tags = [p["Version"] for p in packages if p["Package"] == name and p["Architecture"] == "amd64"]
    elif name == "rust-toolchain":
        tags = [tomllib.loads(raw.decode())["pkg"]["rust"]["version"].split()[0]]
    elif name == "wg":
        tags = re.findall(r">(v\d+\.\d+\.\d{8})</a>", raw.decode())
    elif name == "kafka":
        tags = re.findall(r'href="(\d+\.\d+\.\d+)/"', raw.decode())
    elif check.policy == "slot":
        releases = [json.loads(line) for line in raw.splitlines() if line]
        stable = [r["vers"] for r in releases if not r["yanked"] and re.fullmatch(r"\d+\.\d+\.\d+", r["vers"])]
        if check.current not in stable:
            raise ValueError("pinned slot is missing or yanked on crates.io")
        line = check.current.rsplit(".", 1)[0] + "."
        tags = [t for t in stable if t.startswith(line)]
        info["registry_latest"] = max(stable, key=version_key)
    else:
        data = json.loads(raw)
        if name == "golang":
            tags = [r["version"].removeprefix("go") for r in data if r["stable"]]
        elif name == "nodejs":
            tags = [r["version"] for r in data if r["lts"]]
        elif name == "code":
            # The stable feed also retains historical "-preview" and "-release" labels.
            tags = [tag for tag in data if re.fullmatch(r"\d+\.\d+\.\d+", tag)]
        elif name == "garage":
            tags = [r["version"] for group in data if group["name"] == "Release" for r in group["builds"]
                    if re.fullmatch(r"v?\d+\.\d+\.\d+", r["version"])]
        elif name == "magpie-cli":
            version = data["version"]
            version_key(version)
            return dict(latest=version, tag="v" + version, url=data["url"])
        else:  # Grafana stable or a plugin in the official catalog.
            tags = [data["version"]]
    tag = max(tags, key=version_key)
    return dict(latest=tag.removeprefix("v"), tag="go" + tag if name == "golang" else tag, url=url, **info)


def scan(selected, jobs, env):
    tasks, rows = [], []
    for name, path in selected.items():
        try:
            tasks.extend(list(checks(name, path)))
        except (OSError, EOFError, ValueError, KeyError, tarfile.TarError) as exc:
            rows.append(dict(package=name, current=None, status="error", error=str(exc)))
    active = {c.source for c in tasks if c.policy not in ("curated", "frozen")}
    projects = sorted(s for s in active if not s.startswith("https://"))
    groups = [projects[i:i + BATCH] for i in range(0, len(projects), BATCH)]
    requests = len(groups)
    sources, costs = {}, []
    limited = Event()
    with ThreadPoolExecutor(max_workers=jobs) as pool:
        pending = {pool.submit(github, group, env, limited): group for group in groups}
        for url in sorted(active - set(projects)):
            cmd = ["curl", "-fsSL", "--max-time", "40", "-A", "infra-pkg/check-update", url]
            pending[pool.submit(subprocess.run, cmd, env=env, capture_output=True)] = url
        for future in as_completed(pending):
            source = pending[future]
            try:
                result = future.result()
                if isinstance(source, list):
                    records, quota = result
                    sources.update(records)
                    if quota is None:
                        requests -= 1
                    elif "cost" in quota:
                        costs.append(quota["cost"])
                else:
                    if result.returncode:
                        raise ValueError(result.stderr.decode().strip())
                    sources[source] = result.stdout
            except (OSError, ValueError, subprocess.SubprocessError) as exc:
                for key in source if isinstance(source, list) else [source]:
                    sources[key] = {"error": str(exc)}

    for c in tasks:
        row = dict(package=c.package, component=c.component, current=c.current, source=c.source)
        try:
            if c.policy in ("curated", "frozen"):
                row.update(status=c.policy, url=c.source or "https://grafana.com/grafana/plugins/")
            else:
                data = sources[c.source]
                if isinstance(data, dict) and "error" in data:
                    raise ValueError(data["error"])
                row.update(published(c, data) if isinstance(data, dict) else catalog(c, data))
                before, after = map(version_key, (c.current, row["latest"]))
                row["status"] = c.policy or ("update" if before < after else "ahead" if before > after else "current")
                if row.get("tag_hint") and row["status"] == "current":
                    row["status"] = "tag-ahead"
        except (ValueError, OSError, EOFError, KeyError, IndexError, TypeError) as exc:
            row.update(status="error", error=str(exc))
        rows.append(row)
    rows.sort(key=lambda r: (r["package"], r.get("component", "")))
    slot_tips = {v for r in rows if r["status"] == "slot" for v in (r["latest"], r["registry_latest"])}
    new_slots = [v for v in sorted(slot_tips, key=version_key)
                 if not (ROOT / ("cargo-pgrx-" + v.replace(".", "")) / "Makefile").is_file()]
    return {"github_requests": requests, "github_points": sum(costs) if len(costs) == requests else None,
            "github_repositories": len(projects), "new_slots": new_slots, "results": rows}


def main():
    parser = argparse.ArgumentParser(description=__doc__, epilog="GitHub uses the active gh login or GH_TOKEN.")
    parser.add_argument("packages", nargs="*", help="recipe name(s), default: all")
    parser.add_argument("-n", type=int, default=4, metavar="JOBS", help="maximum concurrent requests (default: 4)")
    parser.add_argument("--proxy", help="HTTP(S) proxy; defaults to the environment")
    parser.add_argument("--json", action="store_true", help="print machine-readable results")
    args = parser.parse_args()
    if args.n < 1:
        parser.error("-n must be positive")
    paths = {p.parent.name: p for p in sorted(ROOT.glob("*/Makefile"))}
    names = {n if n in paths else ALIASES.get(n, n) for n in args.packages} or set(paths)
    if unknown := names - paths.keys():
        parser.error("unknown package(s): " + ", ".join(sorted(unknown)))
    env = os.environ.copy()
    if args.proxy is not None:
        for key in ("http_proxy", "https_proxy", "HTTP_PROXY", "HTTPS_PROXY"):
            env[key] = args.proxy
    result = scan({n: paths[n] for n in sorted(names)}, args.n, env)
    if args.json:
        print(json.dumps(result, ensure_ascii=False, indent=2))
    else:
        print(f"{'PACKAGE':40} {'RECIPE':23} {'UPSTREAM':23} STATUS / SOURCE")
        for r in result["results"]:
            label = "/".join(filter(None, (r["package"], r.get("component"))))
            note = r.get("error") or r.get("url", "")
            if r.get("tag_hint"):
                note += "  newer tag: " + r["tag_hint"]
            if r.get("other_channel_tag"):
                note += "  other release line: " + r["other_channel_tag"]
            if r.get("registry_latest"):
                note += "  registry: " + r["registry_latest"]
            print(f"{label:40} {r['current'] or '-':23} {r.get('tag') or '-':23} {r['status']:10} {note}")
        for version in result["new_slots"]:
            print(f"new cargo-pgrx slot: {version}")
        print(f"Recipes {len(names)} | GitHub requests {result['github_requests']} | "
              f"GraphQL points {result['github_points']}", file=sys.stderr)
    return int(any(r["status"] == "error" for r in result["results"]))


if __name__ == "__main__":
    sys.exit(main())
