# Grafana Plugins

`plugins-13.4.1.tar.gz` is an intentionally curated one-shot archive. The
package recipe verifies the archive's pinned checksum but does not attempt to
reconstruct it from individual upstream releases.

```bash
grafana cli plugins install grafana-exploretraces-app
grafana cli plugins install grafana-lokiexplore-app
grafana cli plugins install grafana-metricsdrilldown-app
grafana cli plugins install grafana-pyroscope-app

grafana cli plugins install knightss27-weathermap-panel
grafana cli plugins install marcusolsson-calendar-panel
grafana cli plugins install marcusolsson-dynamictext-panel
grafana cli plugins install marcusolsson-hourly-heatmap-panel
grafana cli plugins install marcusolsson-json-datasource
grafana cli plugins install marcusolsson-static-datasource
grafana cli plugins install marcusolsson-treemap-panel
grafana cli plugins install volkovlabs-echarts-panel
grafana cli plugins install volkovlabs-form-panel
grafana cli plugins install volkovlabs-grapi-datasource
grafana cli plugins install volkovlabs-image-panel
grafana cli plugins install volkovlabs-rss-datasource
grafana cli plugins install volkovlabs-table-panel
grafana cli plugins install volkovlabs-variable-panel
```


```bash

cd /tmp
mkdir plugins
cp -rf /var/lib/grafana/plugins/knightss27-weathermap-panel        /tmp/plugins/                    
cp -rf /var/lib/grafana/plugins/marcusolsson-calendar-panel        /tmp/plugins/                    
cp -rf /var/lib/grafana/plugins/marcusolsson-dynamictext-panel     /tmp/plugins/                       
cp -rf /var/lib/grafana/plugins/marcusolsson-hourly-heatmap-panel  /tmp/plugins/                          
cp -rf /var/lib/grafana/plugins/marcusolsson-json-datasource       /tmp/plugins/                     
cp -rf /var/lib/grafana/plugins/marcusolsson-static-datasource     /tmp/plugins/                       
cp -rf /var/lib/grafana/plugins/marcusolsson-treemap-panel         /tmp/plugins/                   
cp -rf /var/lib/grafana/plugins/volkovlabs-echarts-panel           /tmp/plugins/                 
cp -rf /var/lib/grafana/plugins/volkovlabs-form-panel              /tmp/plugins/              
cp -rf /var/lib/grafana/plugins/volkovlabs-grapi-datasource        /tmp/plugins/                    
cp -rf /var/lib/grafana/plugins/volkovlabs-image-panel             /tmp/plugins/               
cp -rf /var/lib/grafana/plugins/volkovlabs-rss-datasource          /tmp/plugins/                  
cp -rf /var/lib/grafana/plugins/volkovlabs-table-panel             /tmp/plugins/               
cp -rf /var/lib/grafana/plugins/volkovlabs-variable-panel          /tmp/plugins/                  

tar -cvf /tmp/plugins-13.2.3.tar.gz plugins
scp meta:/tmp/plugins-13.2.3.tar.gz tarball/
make grafana-plugins
```

## 2026-09-19 bundle

Pinned Grafana catalog releases; each downloaded ZIP was verified against the catalog SHA256.

| Plugin | Version | SHA256 of downloaded ZIP |
|---|---|---|
| knightss27-weathermap-panel | 0.4.3 | preserved from the checksum-pinned 13.0.0 bundle |
| marcusolsson-calendar-panel | 4.2.4 | a6a3f3ff0173c777dfc8c6180a8a37e1ba1fe5443f433ebb57f13d7384128b38 |
| marcusolsson-dynamictext-panel | 6.3.0 | 9e86d31dcfc6b9c7f0c8318cb313e90e29bdb71cdfca08b55058dde9747e9cb7 |
| marcusolsson-hourly-heatmap-panel | 2.0.1 | preserved from the checksum-pinned 13.0.0 bundle |
| marcusolsson-json-datasource | 1.4.2 | 71814c1c4f5df0c09bc6609a56ed0766f2db0a03a92bfe8f2ef6f3ca7b7efd04 |
| marcusolsson-static-datasource | 6.1.1 | 32de6f19e6213783f5e636714d6cad99f75e3c8dc0e0aabe4a21f1bc23ac93a0 |
| marcusolsson-treemap-panel | 2.1.1 | preserved from the checksum-pinned 13.0.0 bundle |
| volkovlabs-echarts-panel | 7.2.5 | e49f520eef92f391d11c77a94f5503b540451e9e755da9ac5cb3553a8e5db3b5 |
| volkovlabs-form-panel | 6.3.5 | 6ccab1571d1188c58a309f57336b90a59af5173f0439a0acf565bd859dc0885b |
| volkovlabs-grapi-datasource | 3.6.0 | preserved from the checksum-pinned 13.0.0 bundle |
| volkovlabs-image-panel | 7.3.3 | 1d6da708a27adb80a8d277470fd94c8129da986952ae57ef0cccb12fc3de8f05 |
| volkovlabs-rss-datasource | 4.4.1 | 49a4b3aed02207dec8336b1ed512c1924a597858cc9af4bda394a2d9a18ebfe7 |
| volkovlabs-table-panel | 3.6.8 | 89322330f4ebe7c0aeff76dc3ae1f3f48ada36e1dd1162a772fcf2fa8303a1ab |
| volkovlabs-variable-panel | 5.2.0 | 333c4a389843734aa88083c29e17f96c6fc6712cd3e916f063153cd508ff34ef |

## 2026-10-10 bundle

Updated `marcusolsson-json-datasource` from 1.4.2 to 1.4.3 using the official catalog ZIP and SHA256. The other 13 plugins retain the files from the checksum-pinned 13.2.2 bundle.

| Plugin | Version | SHA256 of downloaded ZIP |
|---|---|---|
| marcusolsson-json-datasource | 1.4.3 | cc10e0bf7a1083aeb23013a089b508071c12688ca2a87d4ae2e04ee1f3f201ac |

Archive SHA256: `7a29f5b909f0bd529fa61eec834803d78d733e87d8c76e90c4ba83930fb5a709`.

## 2026-11-09 bundle

Updated six plugins from the official Grafana catalog through the port 8888 proxy. All ZIPs match the catalog SHA256; the other eight plugin directories are byte-for-byte preserved from the checksum-pinned 13.2.3 bundle. The curated bundle contains 14 plugins.

| Plugin | Version | SHA256 of downloaded ZIP |
|---|---|---|
| marcusolsson-dynamictext-panel | 6.3.1 | ed6f7e8b07fa6bc6922c3e6a41948408833bb0c60a2a867579437048718dc5d5 |
| marcusolsson-json-datasource | 1.4.4 | 89082937497a3d2dd9c57f05fb8b6f6f453af6accae557086fc727691dfb97df |
| volkovlabs-echarts-panel | 7.3.0 | b3255abba531d1c9878354dc59e393edd337019b4305c123a5ed42b4b10ce921 |
| volkovlabs-form-panel | 6.3.6 | 4e9d8b05b5ccee22fcba47f518a34888a96f0a0c884ccd218b0ae4bddfa11a34 |
| volkovlabs-image-panel | 7.3.4 | debf607e24b3eddb2c50005df6f5f54bd82e263d76ae080ef69860d06e506253 |
| volkovlabs-table-panel | 3.6.9 | 33202b75f1f940b6a2789fdf3f89d9a75141f8560a8247dfb7244890d649763f |

Archive SHA256: `570d16041f1a222f8aeb0169fce34e17729cda0460c68894a1d4caf5c61d0935`.

## 2026-11-21 bundle

Updated `marcusolsson-json-datasource` from 1.4.4 to 1.4.5 using the official
Grafana catalog ZIP through port 8888. Its SHA256 matches the catalog. The
other 13 plugin directories are preserved from the checksum-pinned 13.3.0 bundle.

| Plugin | Version | SHA256 of downloaded ZIP |
|---|---|---|
| marcusolsson-json-datasource | 1.4.5 | 41bd2eb72eac37f5e089538341b54c97e02e7430d8ead471a6945b447601fb86 |

Archive SHA256: `d4783b1c718560d83c7f9adef2e45a190bcf43d8306a65aaf28e94fb45b22f08`.

## 2026-12-05 bundle

Updated marcusolsson-json-datasource to 1.4.6. The official ZIP matches the Grafana catalog SHA256 `c76c7d60dcfa452dba36a8e8ddb5bdfc01de3450b43b8a64646c5109253ddeb0`. The other 13 plugins are retained from 13.3.1. Bundle SHA256 `821bee0ee44855c887110992005e681d30ed77caca5b3957a0a6e02b670f8d4d`.

## 2026-12-25 bundle

Updated `marcusolsson-static-datasource` from 6.1.1 to 6.1.2. The [catalog ZIP](https://grafana.com/api/plugins/marcusolsson-static-datasource/versions/6.1.2/download) matches SHA256 `17d5cf4ffa766f3f533a0382fc1f5a02098cfd37630d2f14d833b6d81b664e7d`. All files in the other 13 plugins match the pinned 13.3.2 archive. Bundle SHA256 `f5c100b8d3e0c1a2c9a9498c8871575c23b8c550032359253e899d15eeeb0505`.
