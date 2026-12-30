<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/logo-white.png">
  <source media="(prefers-color-scheme: light)" srcset="assets/logo-black.png">
  <img alt="a logo for iran clash rules in both dark and light mode" src="assets/logo-black.png">
</picture>

<p align="center">
<img alt="GitHub Workflow Status" src="https://img.shields.io/github/actions/workflow/status/FDeghy/Iran-clash-rules/release.yml?event=schedule&style=for-the-badge&logo=github&cacheSeconds=3600">
<img alt="GitHub release" src="https://img.shields.io/github/v/release/FDeghy/Iran-clash-rules?style=for-the-badge&cacheSeconds=3600">
<img alt="GitHub Release Date" src="https://img.shields.io/github/release-date/FDeghy/Iran-clash-rules?display_date=published_at&style=for-the-badge&cacheSeconds=3600">
<img alt="License" src="https://img.shields.io/github/license/FDeghy/Iran-clash-rules?style=for-the-badge&color=blue&cacheSeconds=3600">
</p>

# :writing_hand: Introduction

An enhanced and All-in-One set of geo-location routing files optimized for Iranian users to use in Clash/Clash.Meta.

:bulb: For V2Ray geolocation rules, see [Iran V2Ray Rules](https://github.com/FDeghy/Iran-v2ray-rules).

:bulb: For Sing-Box geolocation rules please refer to [Iran Sing-Box Rules](https://github.com/Chocolate4U/Iran-sing-box-rules)

# :page_with_curl: Categories

> [!IMPORTANT]
> Domain and IP providers are available in `text`, `yaml`, and Mihomo's binary `mrs` format. Classical providers support `text` and `yaml`. Text providers require Clash Premium 1.15.0+ or Clash.Meta 1.14.4+. Older clients can use YAML.

## Classical Rules

- `apps.txt`, `apps.yaml`  
  Contains a list of Persian Android apps.

- `irasn.txt`, `irasn.yaml`  
  Contains a list of Iran ASN numbers.

## Domain Rules

- `ir.txt`, `ir.yaml`  
  Contains Iranian domain suffixes and a rule matching all `.ir` domains.

- `ir-lite.txt`, `ir-lite.yaml`  
  Uses the source fork's `ir-lite` list, which currently has the same suffix rules as `ir`.

- `ir-domains.txt`, `ir-domains.yaml`, `ir-domains.mrs` — Matches only the hostnames listed in the source fork. Subdomains require their own entries.

- `sanctioned.txt`, `sanctioned.yaml`, `sanctioned.mrs` — Matches domains of services that restrict access from Iranian IPs. It combines DNSPro and the FDeghy fork of DynX-AntiBan.

- `ads.txt`, `ads.yaml`  
  Contains a list of Persian advertisement and tracking domains.

- `category-ads-all.txt`, `category-ads-all.yaml`  
  Combines Persian and international ad and tracking lists. The Clash providers preserve the source fork's exact matches and exclusions, including `adtng.com`.

For a category with keyword rules, add its `-keywords.txt` or `-keywords.yaml` file as a second provider with `behavior: classical` and apply the same routing policy. For example, use `category-ads-all-keywords.yaml` alongside `category-ads-all.mrs` to match all three rule types. The regular TXT, YAML, and MRS domain providers support exact and suffix matches.

- `malware.txt`, `malware.yaml`  
  Contains a list of active malware domains.

- `phishing.txt`, `phishing.yaml`  
  Contains a list of scam and phishing domains.

- `cryptominers.txt`, `cryptominers.yaml`  
  Contains a list of cryptocurrency miners that run in the background of a web browser and affect system performance.

- `social.txt`,`social.yaml`  
  Contains Domain Addresses of popular social media platforms, including `Facebook`, `Instagram`, `Whatsapp`, `Twitter`, `LinkedIn`, `MySpace`, `Pinterest`, `Tumblr`, `Reddit`, `TikTok`, `clubhouse`.

- `nsfw.txt`,`nsfw.yaml`
  Contains a list of porn and gambling websites.

## IP Rules

- `ircidr.txt`, `ircidr.yaml`  
  Contains Iran IP addresses from Maxmind database and IP addresses of Iranian messengers such as `eitaa`, `rubika`, etc.

- `private.txt`, `private.yaml`  
  Contains a list of local (LAN) IP addresses.

- `arvancloud.txt`, `arvancloud.yaml`  
  Contains the IP addresses of ArvanCloud.ir CDN.

- `derakcloud.txt`, `derakcloud.yaml`  
  Contains the IP addresses of Derak.cloud CDN.

- `iranserver.txt`, `iranserver.yaml`  
  Contains the IP addresses of IranServer.com CDN.

- `parspack.txt`, `parspack.yaml`  
  Contains the IP addresses of ParsPack.com CDN.

- `cloudflare.txt`, `cloudflare.yaml`  
  Contains the IP addresses of Cloudflare CDN.

- `google.txt`, `google.yaml`  
  Contains the IP addresses of Google, GoogleCloud and GoogleBot.

- `amazon.txt`, `amazon.yaml`  
  Contains the IP addresses of Amazon and Amazon Web Services (AWS).

- `microsoft.txt`, `microsoft.yaml`  
  Contains the IP addresses of Microsoft and Azure Platform.

- `bing.txt`, `bing.yaml`  
  Contains the IP addresses of Bing and Bingbot.

- `github.txt`, `github.yaml`  
  Contains the IP addresses of GitHub.

- `facebook.txt`, `facebook.yaml`  
  Contains the IP addresses of the Meta ecosystem, including Facebook, Instagram and WhatsApp.

- `twitter.txt`, `twitter.yaml`  
  Contains the IP addresses of Twitter (now called X!).

- `telegram.txt`, `telegram.yaml`  
  Contains the IP addresses of Telegram Messenger.

- `oracle.txt`, `oracle.yaml`  
  Contains the IP addresses of Oracle Cloud.

- `digitalocean.txt`, `digitalocean.yaml`  
  Contains the IP addresses of DigitalOcean related services.

- `linode.txt`, `linode.yaml`  
  Contains the IP addresses of Linode related services.

- `openai.txt`, `openai.yaml`  
  Contains the IP addresses of OpenAI and ChatGPT.

- `phishing-ip.txt`, `phishing-ip.yaml`  
  Contains Phishing IP addresses.

- `malware-ip.txt`, `malware-ip.yaml`  
  Contains Active Malware IP addresses.

The `cdn` provider aggregates CDN networks from the source fork. `akamai`, `bunnycdn`, `cloudfront`, `fastly`, `gcore`, `netflix`, and `tor` also have individual providers. The build publishes `edgio` when the source release contains its standalone CIDR list. All of these providers have `.txt`, `.yaml`, and `.mrs` variants.

## Meta GeoIP

> [!NOTE]
> Only usable in Clash.Meta.

GeoIP database in Clash.Meta format.

- `geoip.metadb`  
  Same as [GeoIP](https://github.com/FDeghy/Iran-v2ray-rules#geoip) but in Clash.Meta format.
- `geoip-lite.metadb`  
  Same as [GeoIP-Lite](https://github.com/FDeghy/Iran-v2ray-rules#geoip-lite) but in Clash.Meta format.
- `security-ip.metadb`  
  Same as [Security-IP](https://github.com/FDeghy/Iran-v2ray-rules#security-ip) but in Clash.Meta format.
- `geoip-services.metadb` — GeoIP database for service and CDN categories.
- `cdn-ip.metadb` — GeoIP database containing the aggregate `cdn` category.

## Iran GeoSite

`geosite-ir.dat` is a compact alternative to the full GeoSite database for Mihomo. It contains `ir`, `category-ir`, `ir-domains`, and `sanctioned`, plus the `cn` category Mihomo requires when loading a GeoSite database. Use the full database if your configuration references other categories.

# :arrow_down: How to download

The workflow publishes the generated files and `SHA256SUMS` to the [release branch](https://github.com/FDeghy/Iran-clash-rules/tree/release) and [GitHub Releases](https://github.com/FDeghy/Iran-clash-rules/releases). To get an MRS provider from the release branch or jsDelivr, use the same filename as its text provider with `.mrs` as the extension.

## <picture><source media="(prefers-color-scheme: dark)" srcset="https://cdn.simpleicons.org/github/white"><source media="(prefers-color-scheme: light)" srcset="https://cdn.simpleicons.org/github/dark"><img height="32" width="32" alt="github logo in dark and light mode." src="https://cdn.simpleicons.org/github/dark"></picture> From GitHub

- IR

  - `text` [https://raw.githubusercontent.com/FDeghy/Iran-clash-rules/release/ir.txt](https://raw.githubusercontent.com/FDeghy/Iran-clash-rules/release/ir.txt)
  - `yaml` [https://raw.githubusercontent.com/FDeghy/Iran-clash-rules/release/ir.yaml](https://raw.githubusercontent.com/FDeghy/Iran-clash-rules/release/ir.yaml)

- IR-Lite

  - `text` [https://raw.githubusercontent.com/FDeghy/Iran-clash-rules/release/ir-lite.txt](https://raw.githubusercontent.com/FDeghy/Iran-clash-rules/release/ir-lite.txt)
  - `yaml` [https://raw.githubusercontent.com/FDeghy/Iran-clash-rules/release/ir-lite.yaml](https://raw.githubusercontent.com/FDeghy/Iran-clash-rules/release/ir-lite.yaml)

- Category-ads-all

  - `text` [https://raw.githubusercontent.com/FDeghy/Iran-clash-rules/release/category-ads-all.txt](https://raw.githubusercontent.com/FDeghy/Iran-clash-rules/release/category-ads-all.txt)
  - `yaml` [https://raw.githubusercontent.com/FDeghy/Iran-clash-rules/release/category-ads-all.yaml](https://raw.githubusercontent.com/FDeghy/Iran-clash-rules/release/category-ads-all.yaml)

- Malware

  - `text` [https://raw.githubusercontent.com/FDeghy/Iran-clash-rules/release/malware.txt](https://raw.githubusercontent.com/FDeghy/Iran-clash-rules/release/malware.txt)
  - `yaml` [https://raw.githubusercontent.com/FDeghy/Iran-clash-rules/release/malware.yaml](https://raw.githubusercontent.com/FDeghy/Iran-clash-rules/release/malware.yaml)

- Phishing

  - `text` [https://raw.githubusercontent.com/FDeghy/Iran-clash-rules/release/phishing.txt](https://raw.githubusercontent.com/FDeghy/Iran-clash-rules/release/phishing.txt)
  - `yaml` [https://raw.githubusercontent.com/FDeghy/Iran-clash-rules/release/phishing.yaml](https://raw.githubusercontent.com/FDeghy/Iran-clash-rules/release/phishing.yaml)

- CryptoMiners

  - `text` [https://raw.githubusercontent.com/FDeghy/Iran-clash-rules/release/cryptominers.txt](https://raw.githubusercontent.com/FDeghy/Iran-clash-rules/release/cryptominers.txt)
  - `yaml` [https://raw.githubusercontent.com/FDeghy/Iran-clash-rules/release/cryptominers.yaml](https://raw.githubusercontent.com/FDeghy/Iran-clash-rules/release/cryptominers.yaml)

- Apps

  - `text` [https://raw.githubusercontent.com/FDeghy/Iran-clash-rules/release/apps.txt](https://raw.githubusercontent.com/FDeghy/Iran-clash-rules/release/apps.txt)
  - `yaml` [https://raw.githubusercontent.com/FDeghy/Iran-clash-rules/release/apps.yaml](https://raw.githubusercontent.com/FDeghy/Iran-clash-rules/release/apps.yaml)

- IRASN

  - `text` [https://raw.githubusercontent.com/FDeghy/Iran-clash-rules/release/irasn.txt](https://raw.githubusercontent.com/FDeghy/Iran-clash-rules/release/irasn.txt)
  - `yaml` [https://raw.githubusercontent.com/FDeghy/Iran-clash-rules/release/irasn.yaml](https://raw.githubusercontent.com/FDeghy/Iran-clash-rules/release/irasn.yaml)

- IRcidr

  - `text` [https://raw.githubusercontent.com/FDeghy/Iran-clash-rules/release/ircidr.txt](https://raw.githubusercontent.com/FDeghy/Iran-clash-rules/release/ircidr.txt)
  - `yaml` [https://raw.githubusercontent.com/FDeghy/Iran-clash-rules/release/ircidr.yaml](https://raw.githubusercontent.com/FDeghy/Iran-clash-rules/release/ircidr.yaml)

- Private

  - `text` [https://raw.githubusercontent.com/FDeghy/Iran-clash-rules/release/private.txt](https://raw.githubusercontent.com/FDeghy/Iran-clash-rules/release/private.txt)
  - `yaml` [https://raw.githubusercontent.com/FDeghy/Iran-clash-rules/release/private.yaml](https://raw.githubusercontent.com/FDeghy/Iran-clash-rules/release/private.yaml)

- ArvanCloud

  - `text` [https://raw.githubusercontent.com/FDeghy/Iran-clash-rules/release/arvancloud.txt](https://raw.githubusercontent.com/FDeghy/Iran-clash-rules/release/arvancloud.txt)
  - `yaml` [https://raw.githubusercontent.com/FDeghy/Iran-clash-rules/release/arvancloud.yaml](https://raw.githubusercontent.com/FDeghy/Iran-clash-rules/release/arvancloud.yaml)

- DerakCloud

  - `text` [https://raw.githubusercontent.com/FDeghy/Iran-clash-rules/release/derakcloud.txt](https://raw.githubusercontent.com/FDeghy/Iran-clash-rules/release/derakcloud.txt)
  - `yaml` [https://raw.githubusercontent.com/FDeghy/Iran-clash-rules/release/derakcloud.yaml](https://raw.githubusercontent.com/FDeghy/Iran-clash-rules/release/derakcloud.yaml)

- IranServer

  - `text` [https://raw.githubusercontent.com/FDeghy/Iran-clash-rules/release/iranserver.txt](https://raw.githubusercontent.com/FDeghy/Iran-clash-rules/release/iranserver.txt)
  - `yaml` [https://raw.githubusercontent.com/FDeghy/Iran-clash-rules/release/iranserver.yaml](https://raw.githubusercontent.com/FDeghy/Iran-clash-rules/release/iranserver.yaml)

- ParsPack
  - `text` [https://raw.githubusercontent.com/FDeghy/Iran-clash-rules/release/parspack.txt](https://raw.githubusercontent.com/FDeghy/Iran-clash-rules/release/parspack.txt)
  - `yaml` [https://raw.githubusercontent.com/FDeghy/Iran-clash-rules/release/parspack.yaml](https://raw.githubusercontent.com/FDeghy/Iran-clash-rules/release/parspack.yaml)

## <picture><source media="(prefers-color-scheme: dark)" srcset="https://cdn.simpleicons.org/jsdelivr/white"><source media="(prefers-color-scheme: light)" srcset="https://cdn.simpleicons.org/jsdelivr/dark"><img height="32" width="32" alt="github logo in dark and light mode." src="https://cdn.simpleicons.org/jsdelivr/dark"></picture> From jsDelivr CDN

- IR

  - `text` [https://cdn.jsdelivr.net/gh/FDeghy/Iran-clash-rules@release/ir.txt](https://cdn.jsdelivr.net/gh/FDeghy/Iran-clash-rules@release/ir.txt)
  - `yaml` [https://cdn.jsdelivr.net/gh/FDeghy/Iran-clash-rules@release/ir.yaml](https://cdn.jsdelivr.net/gh/FDeghy/Iran-clash-rules@release/ir.yaml)

- IR-Lite

  - `text` [https://cdn.jsdelivr.net/gh/FDeghy/Iran-clash-rules@release/ir-lite.txt](https://cdn.jsdelivr.net/gh/FDeghy/Iran-clash-rules@release/ir-lite.txt)
  - `yaml` [https://cdn.jsdelivr.net/gh/FDeghy/Iran-clash-rules@release/ir-lite.yaml](https://cdn.jsdelivr.net/gh/FDeghy/Iran-clash-rules@release/ir-lite.yaml)

- Category-ads-all

  - `text` [https://cdn.jsdelivr.net/gh/FDeghy/Iran-clash-rules@release/category-ads-all.txt](https://cdn.jsdelivr.net/gh/FDeghy/Iran-clash-rules@release/category-ads-all.txt)
  - `yaml` [https://cdn.jsdelivr.net/gh/FDeghy/Iran-clash-rules@release/category-ads-all.yaml](https://cdn.jsdelivr.net/gh/FDeghy/Iran-clash-rules@release/category-ads-all.yaml)

- Malware

  - `text` [https://cdn.jsdelivr.net/gh/FDeghy/Iran-clash-rules@release/malware.txt](https://cdn.jsdelivr.net/gh/FDeghy/Iran-clash-rules@release/malware.txt)
  - `yaml` [https://cdn.jsdelivr.net/gh/FDeghy/Iran-clash-rules@release/malware.yaml](https://cdn.jsdelivr.net/gh/FDeghy/Iran-clash-rules@release/malware.yaml)

- Phishing

  - `text` [https://cdn.jsdelivr.net/gh/FDeghy/Iran-clash-rules@release/phishing.txt](https://cdn.jsdelivr.net/gh/FDeghy/Iran-clash-rules@release/phishing.txt)
  - `yaml` [https://cdn.jsdelivr.net/gh/FDeghy/Iran-clash-rules@release/phishing.yaml](https://cdn.jsdelivr.net/gh/FDeghy/Iran-clash-rules@release/phishing.yaml)

- CryptoMiners

  - `text` [https://cdn.jsdelivr.net/gh/FDeghy/Iran-clash-rules@release/cryptominers.txt](https://cdn.jsdelivr.net/gh/FDeghy/Iran-clash-rules@release/cryptominers.txt)
  - `yaml` [https://cdn.jsdelivr.net/gh/FDeghy/Iran-clash-rules@release/cryptominers.yaml](https://cdn.jsdelivr.net/gh/FDeghy/Iran-clash-rules@release/cryptominers.yaml)

- Apps

  - `text` [https://cdn.jsdelivr.net/gh/FDeghy/Iran-clash-rules@release/apps.txt](https://cdn.jsdelivr.net/gh/FDeghy/Iran-clash-rules@release/apps.txt)
  - `yaml` [https://cdn.jsdelivr.net/gh/FDeghy/Iran-clash-rules@release/apps.yaml](https://cdn.jsdelivr.net/gh/FDeghy/Iran-clash-rules@release/apps.yaml)

- IRcidr

  - `text` [https://cdn.jsdelivr.net/gh/FDeghy/Iran-clash-rules@release/ircidr.txt](https://cdn.jsdelivr.net/gh/FDeghy/Iran-clash-rules@release/ircidr.txt)
  - `yaml` [https://cdn.jsdelivr.net/gh/FDeghy/Iran-clash-rules@release/ircidr.yaml](https://cdn.jsdelivr.net/gh/FDeghy/Iran-clash-rules@release/ircidr.yaml)

- Private

  - `text` [https://cdn.jsdelivr.net/gh/FDeghy/Iran-clash-rules@release/private.txt](https://cdn.jsdelivr.net/gh/FDeghy/Iran-clash-rules@release/private.txt)
  - `yaml` [https://cdn.jsdelivr.net/gh/FDeghy/Iran-clash-rules@release/private.yaml](https://cdn.jsdelivr.net/gh/FDeghy/Iran-clash-rules@release/private.yaml)

- ArvanCloud

  - `text` [https://cdn.jsdelivr.net/gh/FDeghy/Iran-clash-rules@release/arvancloud.txt](https://cdn.jsdelivr.net/gh/FDeghy/Iran-clash-rules@release/arvancloud.txt)
  - `yaml` [https://cdn.jsdelivr.net/gh/FDeghy/Iran-clash-rules@release/arvancloud.yaml](https://cdn.jsdelivr.net/gh/FDeghy/Iran-clash-rules@release/arvancloud.yaml)

- DerakCloud

  - `text` [https://cdn.jsdelivr.net/gh/FDeghy/Iran-clash-rules@release/derakcloud.txt](https://cdn.jsdelivr.net/gh/FDeghy/Iran-clash-rules@release/derakcloud.txt)
  - `yaml` [https://cdn.jsdelivr.net/gh/FDeghy/Iran-clash-rules@release/derakcloud.yaml](https://cdn.jsdelivr.net/gh/FDeghy/Iran-clash-rules@release/derakcloud.yaml)

- IranServer

  - `text` [https://cdn.jsdelivr.net/gh/FDeghy/Iran-clash-rules@release/iranserver.txt](https://cdn.jsdelivr.net/gh/FDeghy/Iran-clash-rules@release/iranserver.txt)
  - `yaml` [https://cdn.jsdelivr.net/gh/FDeghy/Iran-clash-rules@release/iranserver.yaml](https://cdn.jsdelivr.net/gh/FDeghy/Iran-clash-rules@release/iranserver.yaml)

- ParsPack
  - `text` [https://cdn.jsdelivr.net/gh/FDeghy/Iran-clash-rules@release/parspack.txt](https://cdn.jsdelivr.net/gh/FDeghy/Iran-clash-rules@release/parspack.txt)
  - `yaml` [https://cdn.jsdelivr.net/gh/FDeghy/Iran-clash-rules@release/parspack.yaml](https://cdn.jsdelivr.net/gh/FDeghy/Iran-clash-rules@release/parspack.yaml)

# :computer: Usage

## Clash and Clash.Meta

Add the following to the rule section of your clash/clash.meta client configuration:

### TEXT Format

```
rule-providers:
  ir:
    type: http
    format: text
    behavior: domain
    url: "https://raw.githubusercontent.com/FDeghy/Iran-clash-rules/release/ir.txt"
    path: ./ruleset/ir.txt
    interval: 86400
  ads:
    type: http
    format: text
    behavior: domain
    url: "https://raw.githubusercontent.com/FDeghy/Iran-clash-rules/release/ads.txt"
    path: ./ruleset/ads.txt
    interval: 86400
  malware:
    type: http
    format: text
    behavior: domain
    url: "https://raw.githubusercontent.com/FDeghy/Iran-clash-rules/release/malware.txt"
    path: ./ruleset/malware.txt
    interval: 86400
  phishing:
    type: http
    format: text
    behavior: domain
    url: "https://raw.githubusercontent.com/FDeghy/Iran-clash-rules/release/phishing.txt"
    path: ./ruleset/phishing.txt
    interval: 86400
  cryptominers:
    type: http
    format: text
    behavior: domain
    url: "https://raw.githubusercontent.com/FDeghy/Iran-clash-rules/release/cryptominers.txt"
    path: ./ruleset/cryptominers.txt
    interval: 86400
  apps:
    type: http
    format: text
    behavior: classical
    url: "https://raw.githubusercontent.com/FDeghy/Iran-clash-rules/release/apps.txt"
    path: ./ruleset/apps.txt
    interval: 86400
  ircidr:
    type: http
    format: text
    behavior: ipcidr
    url: "https://raw.githubusercontent.com/FDeghy/Iran-clash-rules/release/ircidr.txt"
    path: ./ruleset/ircidr.txt
    interval: 86400
  private:
    type: http
    format: text
    behavior: ipcidr
    url: "https://raw.githubusercontent.com/FDeghy/Iran-clash-rules/release/private.txt"
    path: ./ruleset/private.txt
    interval: 86400
  irasn:
    type: http
    format: text
    behavior: classical
    url: "https://raw.githubusercontent.com/FDeghy/Iran-clash-rules/release/irasn.txt"
    path: ./ruleset/irasn.txt
    interval: 86400

rules :
  - RULE-SET,private,DIRECT,no-resolve
  - RULE-SET,apps,DIRECT
  - RULE-SET,ads,REJECT
  - RULE-SET,malware,REJECT
  - RULE-SET,phishing,REJECT
  - RULE-SET,cryptominers,REJECT
  - RULE-SET,ir,DIRECT
  - RULE-SET,ircidr,DIRECT
  - RULE-SET,irasn,DIRECT
  - MATCH,PROXY
```

### YAML Format

```
rule-providers:
  ir:
    type: http
    format: yaml
    behavior: domain
    url: "https://raw.githubusercontent.com/FDeghy/Iran-clash-rules/release/ir.yaml"
    path: ./ruleset/ir.yaml
    interval: 86400
  ads:
    type: http
    format: yaml
    behavior: domain
    url: "https://raw.githubusercontent.com/FDeghy/Iran-clash-rules/release/ads.yaml"
    path: ./ruleset/ads.yaml
    interval: 86400
  malware:
    type: http
    format: yaml
    behavior: domain
    url: "https://raw.githubusercontent.com/FDeghy/Iran-clash-rules/release/malware.yaml"
    path: ./ruleset/malware.yaml
    interval: 86400
  phishing:
    type: http
    format: yaml
    behavior: domain
    url: "https://raw.githubusercontent.com/FDeghy/Iran-clash-rules/release/phishing.yaml"
    path: ./ruleset/phishing.yaml
    interval: 86400
  cryptominers:
    type: http
    format: yaml
    behavior: domain
    url: "https://raw.githubusercontent.com/FDeghy/Iran-clash-rules/release/cryptominers.yaml"
    path: ./ruleset/cryptominers.yaml
    interval: 86400
  apps:
    type: http
    format: yaml
    behavior: classical
    url: "https://raw.githubusercontent.com/FDeghy/Iran-clash-rules/release/apps.yaml"
    path: ./ruleset/apps.yaml
    interval: 86400
  ircidr:
    type: http
    format: yaml
    behavior: ipcidr
    url: "https://raw.githubusercontent.com/FDeghy/Iran-clash-rules/release/ircidr.yaml"
    path: ./ruleset/ircidr.yaml
    interval: 86400
  private:
    type: http
    format: yaml
    behavior: ipcidr
    url: "https://raw.githubusercontent.com/FDeghy/Iran-clash-rules/release/private.yaml"
    path: ./ruleset/private.yaml
    interval: 86400
  irasn:
    type: http
    format: yaml
    behavior: classical
    url: "https://raw.githubusercontent.com/FDeghy/Iran-clash-rules/release/irasn.yaml"
    path: ./ruleset/irasn.yaml
    interval: 86400

rules :
  - RULE-SET,private,DIRECT,no-resolve
  - RULE-SET,apps,DIRECT
  - RULE-SET,ads,REJECT
  - RULE-SET,malware,REJECT
  - RULE-SET,phishing,REJECT
  - RULE-SET,cryptominers,REJECT
  - RULE-SET,ir,DIRECT
  - RULE-SET,ircidr,DIRECT
  - RULE-SET,irasn,DIRECT
  - MATCH,PROXY
```

> [!NOTE]
> Currently there is a problem with "ClashMetaForAndroid" version 2.8.6 and above, in which it can't match Android package names thus `- RULE-SET,apps,DIRECT` is completely ineffective for now.

## Mihomo

MRS provider example with one domain rule set and one IP rule set.

```yaml
rule-providers:
  ir-domains:
    type: http
    format: mrs
    behavior: domain
    url: "https://raw.githubusercontent.com/FDeghy/Iran-clash-rules/release/ir-domains.mrs"
    path: ./ruleset/ir-domains.mrs
    interval: 86400
  cdn:
    type: http
    format: mrs
    behavior: ipcidr
    url: "https://raw.githubusercontent.com/FDeghy/Iran-clash-rules/release/cdn.mrs"
    path: ./ruleset/cdn.mrs
    interval: 86400
```

Add this to the top of your configuration.

```
geox-url:
  geoip: "https://raw.githubusercontent.com/FDeghy/Iran-v2ray-rules/release/geoip.dat"
  geosite: "https://raw.githubusercontent.com/FDeghy/Iran-v2ray-rules/release/geosite.dat"
  mmdb: "https://raw.githubusercontent.com/FDeghy/Iran-clash-rules/release/geoip.metadb"
  asn: "https://raw.githubusercontent.com/FDeghy/Iran-v2ray-rules/geolite2/GeoLite2-ASN.mmdb"
```

For an Iran-only GeoSite database, set `geox-url.geosite` to the [published `geosite-ir.dat`](https://raw.githubusercontent.com/FDeghy/Iran-clash-rules/release/geosite-ir.dat).

Usage:

```
rules:
  - GEOIP,private,DIRECT,no-resolve
  - GEOSITE,category-ads-all,REJECT
  - GEOSITE,malware,REJECT
  - GEOSITE,phishing,REJECT
  - GEOSITE,cryptominers,REJECT
  - GEOIP,malware,REJECT
  - GEOIP,phishing,REJECT
  - GEOSITE,ir,DIRECT
  - GEOIP,ir,DIRECT
  - MATCH,PROXY
```

# :information_desk_person: How is this made?

The release workflow checks out one snapshot of the [FDeghy Iran V2Ray Rules release branch](https://github.com/FDeghy/Iran-v2ray-rules/tree/release). The Python generator validates the source lists and writes text and YAML providers. Mihomo builds the MRS providers from those same text rules. [MetaCubeX/geo](https://github.com/MetaCubeX/geo) converts the source GeoIP databases to Meta format. The release notes record the V2Ray snapshot commit, and `SHA256SUMS` covers the published assets.

Run the offline generator tests with `python -B -m unittest discover -s tests -v`.

# :handshake: Contribution

All contributions are welcome and appreciated. You can contribute to this project in 2 ways:

1. Contribute to its upstream sources  
   Report Iranian domains to [Iran Hosted Domains](https://github.com/FDeghy/iran-hosted-domains) and Persian ad rules or false positives to [PersianBlocker](https://github.com/PersianBlocker/PersianBlocker).
   Do you know... OK, you got the idea!
2. Contribute directly to this project  
   Report issues, open pull requests, suggest new sources or categories or any idea, in general, to make this repository more useful for everyone.

:raising_hand_man: Also one more thing, if this repository was useful to you, kindly leave a :star: up there so this project can be seen by more people.

# :copyright: License

This project, except for upstream sources, is licensed under the GNU GPLv3 License - see the [LICENSE](LICENSE) file for details.

All rights are reserved for All upstream sources used in this project according to their respective licenses. Please refer to [Sources](#sources) section for more details.

# :package: Sources

## GeoIP

| Source                 | Maintainer           | Home Page                                                                                 | License                                                                              | Category          |
| ---------------------- | -------------------- | ----------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------ | ----------------- |
| GeoLite2               | MaxMind              | [Home Page](https://dev.maxmind.com/geoip/geolite2-free-geolocation-data)                 | [CC BY-SA 4.0](https://dev.maxmind.com/geoip/geolite2-free-geolocation-data#license) | ir, ru, us        |
| IP2Location LITE       | IP2Location          | [Home Page](https://lite.ip2location.com/ip2location-lite)                                | [CC BY-SA 4.0](https://lite.ip2location.com/terms-of-use)                            | ir                |
| ITO GOV                | ITO GOV              | [Home Page](https://eservices.ito.gov.ir/Page/IPListMessenger)                            | N/A                                                                                  | ir(messenger IPs) |
| V2ray-rules-dat        | Loyalsoldier         | [Home Page](https://github.com/Loyalsoldier/v2ray-rules-dat)                              | [GPL-3.0](https://github.com/Loyalsoldier/v2ray-rules-dat/blob/master/LICENSE)       | cn                |
| Arvan Cloud            | Arvan Cloud          | [Home Page](https://www.arvancloud.ir/en/dev/ips)                                         | All rights reserved                                                                  | arvancloud        |
| Derak Cloud            | Derak Cloud          | [Home Page](https://derak.cloud/لیست-بازه-های-ip)                                         | All rights reserved                                                                  | derakcloud        |
| IranServer             | IranServer           | [Home Page](https://docs.iranserver.com/irserver-cloud/cdn/allow-iranserver-ip-addresses) | All rights reserved                                                                  | iranserver        |
| ParsPack               | ParsPack             | [Home Page](https://parspack.com/cdnips.txt)                                              | All rights reserved                                                                  | parspack          |
| Cloudflare             | Cloudflare           | [Home Page](https://www.cloudflare.com/ips)                                               | All rights reserved                                                                  | cloudflare        |
| Telegram               | Telegram             | [Home Page](https://core.telegram.org/resources/cidr.txt)                                 | All rights reserved                                                                  | Telegram          |
| URLhaus                | abuse.ch             | [Home Page](https://urlhaus.abuse.ch)                                                     | [CC0](https://urlhaus.abuse.ch/api/#tos)                                             | malware           |
| Phishing URL Blocklist | malware-filter Group | [Home Page](https://gitlab.com/malware-filter/phishing-filter)                            | [MIT](https://gitlab.com/malware-filter/phishing-filter/-/blob/main/LICENSE)         | phishing          |
| IPRanges               | lord-alfred          | [Home Page](https://github.com/lord-alfred/ipranges)                                      | [CC0 1.0](https://github.com/lord-alfred/ipranges/blob/main/LICENSE)                 | everything else   |

## GeoSite

| Source                      | Maintainer            | Home Page                                                      | License                                                                         | Category        |
| --------------------------- | --------------------- | -------------------------------------------------------------- | ------------------------------------------------------------------------------- | --------------- |
| Iran Hosted Domains         | FDeghy                | [Home Page](https://github.com/FDeghy/iran-hosted-domains) | [MIT](https://github.com/FDeghy/iran-hosted-domains/blob/main/LICENSE)      | ir, ir-domains  |
| PersianBlocker              | PersianBlocker        | [Home Page](https://github.com/PersianBlocker/PersianBlocker) | [AGPL-3.0](https://github.com/PersianBlocker/PersianBlocker/blob/main/LICENSE) | ads             |
| DNS Blocklists              | Hagezi                | [Home Page](https://github.com/hagezi/dns-blocklists)          | All rights reserved                                                             | ads             |
| Ad and tracking server list | Peter Lowe            | [Home Page](https://pgl.yoyo.org/adservers)                    | [McRae GPL](https://pgl.yoyo.org/license)                                       | ads             |
| v2ray-rules-dat             | Loyalsoldier          | [Reject list](https://github.com/Loyalsoldier/v2ray-rules-dat/blob/release/reject-list.txt) | [GPL-3.0](https://github.com/Loyalsoldier/v2ray-rules-dat/blob/master/LICENSE) | category-ads-all |
| AdGuard DNS filter          | Adguard Team          | [Home Page](https://github.com/AdguardTeam/AdGuardSDNSFilter)  | [GPL-3.0](https://github.com/AdguardTeam/AdGuardSDNSFilter/blob/master/LICENSE) | ads             |
| URLhaus                     | abuse.ch              | [Home Page](https://urlhaus.abuse.ch)                          | [CC0](https://urlhaus.abuse.ch/api/#tos)                                        | malware         |
| Phishing URL Blocklist      | malware-filter Group  | [Home Page](https://gitlab.com/malware-filter/phishing-filter) | [MIT](https://gitlab.com/malware-filter/phishing-filter/-/blob/main/LICENSE)    | phishing        |
| NoCoin adblock list         | hoshsadiq             | [Home Page](https://github.com/hoshsadiq/adblock-nocoin-list)  | [MIT](https://github.com/hoshsadiq/adblock-nocoin-list/blob/master/LICENSE)     | cryptominers    |
| Unified Hosts               | StevenBlack           | [Home Page](https://github.com/StevenBlack/hosts)              | [MIT](https://github.com/StevenBlack/hosts/blob/master/license.txt)             | social, nsfw    |
| Domain list community       | Domain list community | [Home Page](https://github.com/v2fly/domain-list-community)    | [MIT](https://github.com/v2fly/domain-list-community/blob/master/LICENSE)       | everything else |

# :warning: Disclaimer

This repository is not affiliated, associated, authorized, endorsed by, or in any way officially connected to any of the aforementioned resources, websites, services, or any entity which this may concern, in any way.  
The data in this repository is gathered from publicly available resources and is provided as-is, intended for informational purposes only with no guarantee of accuracy, liability or availability and We are not responsible for any harm or damage that may arise from using the data in this repository. Please do your research before using any data from this repository.

# :pray: Special Thanks

- All maintainers that are mentioned in this project.
- [Clash](https://github.com/Dreamacro/clash)
- [Clash.Meta](https://github.com/MetaCubeX/Clash.Meta)
- [Loyalsoldier](https://github.com/Loyalsoldier)
