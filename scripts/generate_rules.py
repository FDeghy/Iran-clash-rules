import argparse
import ipaddress
import json
from pathlib import Path
import re
import subprocess
from tempfile import TemporaryDirectory


DOMAIN_FILES = (
    "ir", "ir-lite", "ads", "category-ads-all", "malware", "phishing",
    "cryptominers", "social", "nsfw", "sanctioned",
)
IP_FILES = (
    "private", "arvancloud", "derakcloud", "iranserver", "parspack", "cloudflare",
    "google", "amazon", "microsoft", "bing", "github", "facebook", "twitter",
    "telegram", "oracle", "digitalocean", "linode", "openai", "akamai", "bunnycdn",
    "cdn", "cloudfront", "fastly", "gcore", "netflix", "tor",
)
IP_ALIASES = {"ir": "ircidr", "malware": "malware-ip", "phishing": "phishing-ip"}
TEXT_HEADER = "# Clash rule provider in text format"
KEYWORD_PREFIX = "DOMAIN-KEYWORD,"
DOMAIN = re.compile(r"[a-z0-9_-]+(?:\.[a-z0-9_-]+)*", re.ASCII)
KEYWORD = re.compile(r"[a-z0-9_.-]+", re.ASCII)
PACKAGE = re.compile(r"[A-Za-z0-9_]+(?:\.[A-Za-z0-9_]+)*", re.ASCII)


def domain_rule(value):
    kind, separator, domain = value.lower().partition(":")
    if not separator:
        kind, domain = "domain", kind
    if kind not in {"domain", "full", "keyword"}:
        raise ValueError(f"unsupported domain rule {value!r}")
    pattern = KEYWORD if kind == "keyword" else DOMAIN
    if not pattern.fullmatch(domain):
        raise ValueError(f"invalid domain {domain!r}")
    if kind == "keyword":
        return f"{KEYWORD_PREFIX}{domain}"
    return domain if kind == "full" else f"+.{domain}"


def exact_domain_rule(value):
    if not value.lower().startswith("full:"):
        raise ValueError(f"expected a full: domain rule, got {value!r}")
    return domain_rule(value)


def ip_rule(value):
    try:
        if "%" in value:
            raise ValueError("scoped IP address")
        return str(ipaddress.ip_network(value))
    except ValueError as error:
        raise ValueError(f"invalid IP address or CIDR {value!r}") from error


def app_rule(value):
    if not PACKAGE.fullmatch(value):
        raise ValueError(f"invalid Android package {value!r}")
    return f"PROCESS-NAME,{value}"


def asn_rule(value):
    if not re.fullmatch(r"[0-9]{1,10}", value) or not 1 <= int(value) <= 4294967295:
        raise ValueError(f"invalid ASN {value!r}")
    return f"IP-ASN,{int(value)}"


def read_rules(path, parse):
    rules = {}
    with path.open(encoding="utf-8-sig") as source:
        for number, line in enumerate(source, 1):
            value = line.strip()
            if not value or value.startswith("#"):
                continue
            try:
                rules[parse(value)] = None
            except ValueError as error:
                raise ValueError(f"{path}:{number}: {error}") from error
    if not rules:
        raise ValueError(f"{path}: no rules")
    return list(rules)


def write_provider(staging, name, behavior, rules, mihomo):
    text = staging / f"{name}.txt"
    text.write_text("\n".join([TEXT_HEADER, *rules]) + "\n", encoding="utf-8", newline="\n")
    yaml = staging / f"{name}.yaml"
    payload = "".join(f"  - {json.dumps(rule)}\n" for rule in rules)
    yaml.write_text("payload:\n" + payload, encoding="utf-8", newline="\n")

    if mihomo and behavior != "classical":
        mrs = staging / f"{name}.mrs"
        subprocess.run([mihomo, "convert-ruleset", behavior, "text", text, mrs], check=True)
        if not mrs.is_file() or mrs.stat().st_size == 0:
            raise ValueError(f"{name}: missing or empty MRS output")


def generate(source, apps, asns, output, mihomo):
    has_edgio = (source / "text" / "edgio.txt").exists()
    ip_files = (*IP_FILES, *IP_ALIASES, "edgio") if has_edgio else (*IP_FILES, *IP_ALIASES)
    providers = [
        (name, "domain", source / f"{name}.txt", domain_rule) for name in DOMAIN_FILES
    ] + [
        (IP_ALIASES.get(name, name), "ipcidr", source / "text" / f"{name}.txt", ip_rule)
        for name in ip_files
    ] + [
        ("ir-domains", "domain", source / "ir-domains.txt", exact_domain_rule),
        ("apps", "classical", apps, app_rule),
        ("irasn", "classical", asns, asn_rule),
    ]

    stale = [] if has_edgio else ["edgio.txt", "edgio.yaml", "edgio.mrs"]
    with TemporaryDirectory(dir=output.parent) as temp:
        staging = Path(temp)
        for name, behavior, path, parse in providers:
            rules = read_rules(path, parse)
            if behavior == "domain":
                keywords = [rule for rule in rules if rule.startswith(KEYWORD_PREFIX)]
                if keywords:
                    write_provider(staging, f"{name}-keywords", "classical", keywords, mihomo)
                    rules = [rule for rule in rules if not rule.startswith(KEYWORD_PREFIX)]
                else:
                    stale.extend((f"{name}-keywords.txt", f"{name}-keywords.yaml"))
            if rules:
                write_provider(staging, name, behavior, rules, mihomo)
            else:
                stale.extend(f"{name}.{extension}" for extension in ("txt", "yaml", "mrs"))

        output.mkdir(exist_ok=True)
        for path in staging.iterdir():
            path.replace(output / path.name)
        for filename in stale:
            (output / filename).unlink(missing_ok=True)


def main():
    parser = argparse.ArgumentParser(description="Generate Clash rule providers from a V2Ray release")
    parser.add_argument("--source", type=Path, default=Path("source"))
    parser.add_argument("--apps", type=Path, default=Path("apps.txt"))
    parser.add_argument("--asns", type=Path, default=Path("irasn.txt"))
    parser.add_argument("--output", type=Path, default=Path("release"))
    parser.add_argument("--mihomo", type=Path, help="Mihomo executable for generating MRS providers")
    args = parser.parse_args()
    try:
        mihomo = args.mihomo.resolve(strict=True) if args.mihomo else None
        generate(args.source, args.apps, args.asns, args.output, mihomo)
    except (OSError, ValueError, subprocess.CalledProcessError) as error:
        parser.exit(1, f"{error}\n")


if __name__ == "__main__":
    main()
