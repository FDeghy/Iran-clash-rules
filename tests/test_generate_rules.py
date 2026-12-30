import json
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch

from scripts.generate_rules import generate


GENERATOR = Path(__file__).resolve().parents[1] / "scripts" / "generate_rules.py"
DOMAIN_FILES = (
    "ir", "ir-lite", "ads", "category-ads-all", "malware", "phishing",
    "cryptominers", "social", "nsfw", "sanctioned",
)
IP_FILES = (
    "ir", "private", "arvancloud", "derakcloud", "iranserver", "parspack",
    "cloudflare", "google", "amazon", "microsoft", "bing", "github", "facebook",
    "twitter", "telegram", "oracle", "digitalocean", "linode", "openai",
    "malware", "phishing", "akamai", "bunnycdn", "cdn", "cloudfront", "fastly",
    "gcore", "netflix", "tor",
)


class GenerateRulesTests(unittest.TestCase):
    def setUp(self):
        work = TemporaryDirectory()
        self.addCleanup(work.cleanup)
        self.root = Path(work.name)
        self.output = self.root / "release"
        for name in DOMAIN_FILES:
            self.write(f"source/{name}.txt", "domain:example.org\n")
        self.write("source/ir-domains.txt", "full:example.ir\n")
        for name in IP_FILES:
            self.write(f"source/text/{name}.txt", "192.0.2.0/24\n")
        self.write("apps.txt", "ir.example.app\n")
        self.write("irasn.txt", "64500\n")

    def write(self, name, content):
        path = self.root / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(content, encoding="utf-8")

    def generate(self):
        return subprocess.run(
            [sys.executable, GENERATOR], cwd=self.root, capture_output=True, text=True
        )

    def assert_rules(self, name, expected):
        text = (self.output / f"{name}.txt").read_text(encoding="utf-8").splitlines()
        self.assertEqual([line for line in text if not line.startswith("#")], expected)
        yaml = (self.output / f"{name}.yaml").read_text(encoding="utf-8").splitlines()
        self.assertEqual(yaml[0], "payload:")
        self.assertEqual([json.loads(line.removeprefix("  - ")) for line in yaml[1:]], expected)

    def test_formats_preserve_match_types_and_legacy_names(self):
        self.write("source/ads.txt", "# comment\n\nfull:Example.NET\nexample.edu\ndomain:example.org\nfull:example.net\n")
        self.write("source/text/ir.txt", "192.0.2.0/24\n2001:db8::1\n192.0.2.1\n")
        result = self.generate()
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assert_rules("ads", ["example.net", "+.example.edu", "+.example.org"])
        self.assert_rules("ir", ["+.example.org"])
        self.assert_rules("ircidr", ["192.0.2.0/24", "2001:db8::1/128", "192.0.2.1/32"])
        self.assert_rules("apps", ["PROCESS-NAME,ir.example.app"])
        self.assert_rules("irasn", ["IP-ASN,64500"])
        self.assert_rules("malware-ip", ["192.0.2.0/24"])
        self.assert_rules("phishing-ip", ["192.0.2.0/24"])

    def test_missing_empty_and_invalid_inputs_fail_before_writing(self):
        cases = (
            ("source/ads.txt", None, "ads.txt"),
            ("source/ads.txt", "# empty\n", "no rules"),
            ("source/ads.txt", "regexp:example.*\n", "unsupported domain rule"),
            ("source/ads.txt", "keyword:ad,REJECT\n", "invalid domain"),
            ("source/text/phishing.txt", "192.0.2.0/24\n999.0.0.0/24\n", "invalid IP address or CIDR"),
            ("irasn.txt", "64500\n4294967296\n", "invalid ASN"),
        )
        for path, content, message in cases:
            with self.subTest(path=path, content=content):
                original = (self.root / path).read_text(encoding="utf-8")
                if content is None:
                    (self.root / path).unlink()
                else:
                    self.write(path, content)
                result = self.generate()
                self.write(path, original)
                self.assertNotEqual(result.returncode, 0)
                self.assertIn(message, result.stderr)
                self.assertFalse(self.output.exists())

    def test_keywords_are_published_as_a_separate_classical_provider(self):
        category = "category-ads-all"
        self.write(f"source/{category}.txt", "domain:example.org\nfull:exact.test\nkeyword:-ad.sm.cn\n")
        mrs_rules = {}

        def convert(command, *, check):
            _, _, behavior, _, source, target = command
            mrs_rules[target.stem] = behavior, source.read_text(encoding="utf-8").splitlines()[1:]
            target.write_bytes(b"mock MRS")

        with patch("scripts.generate_rules.subprocess.run", side_effect=convert):
            for content in (None, "keyword:-ad.sm.cn\n", "domain:example.org\n"):
                if content is not None:
                    self.write(f"source/{category}.txt", content)
                generate(
                    self.root / "source", self.root / "apps.txt", self.root / "irasn.txt",
                    self.output, Path("mihomo"),
                )
                if content is None:
                    self.assert_rules(category, ["+.example.org", "exact.test"])
                    self.assertEqual(mrs_rules[category], ("domain", ["+.example.org", "exact.test"]))
                if content == "keyword:-ad.sm.cn\n":
                    for extension in ("txt", "yaml", "mrs"):
                        self.assertFalse((self.output / f"{category}.{extension}").exists())
                if content != "domain:example.org\n":
                    self.assert_rules(f"{category}-keywords", ["DOMAIN-KEYWORD,-ad.sm.cn"])
                else:
                    self.assertFalse((self.output / f"{category}-keywords.txt").exists())
                    self.assertFalse((self.output / f"{category}-keywords.yaml").exists())
        self.assertNotIn(f"{category}-keywords", mrs_rules)

    def test_exact_iran_and_sanctioned_providers(self):
        result = self.generate()
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assert_rules("ir-domains", ["example.ir"])
        self.assert_rules("sanctioned", ["+.example.org"])

        self.write("source/ir-domains.txt", "domain:example.ir\n")
        result = self.generate()
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("expected a full: domain rule", result.stderr)
        self.assert_rules("ir-domains", ["example.ir"])

    def test_service_and_cdn_providers(self):
        self.write("source/text/cdn.txt", "192.0.2.0/24\n2001:db8::/32\n")
        result = self.generate()
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assert_rules("cdn", ["192.0.2.0/24", "2001:db8::/32"])
        for name in ("akamai", "bunnycdn", "cloudfront", "fastly", "gcore", "netflix", "tor"):
            self.assert_rules(name, ["192.0.2.0/24"])
        self.assertFalse((self.output / "edgio.txt").exists())

        self.write("source/text/edgio.txt", "2001:db8::/32\n")
        result = self.generate()
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assert_rules("edgio", ["2001:db8::/32"])

        self.write("source/text/edgio.txt", "invalid\n")
        result = self.generate()
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("invalid IP address or CIDR", result.stderr)
        self.assert_rules("edgio", ["2001:db8::/32"])

        (self.root / "source/text/edgio.txt").unlink()
        result = self.generate()
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertFalse((self.output / "edgio.txt").exists())
        self.assertFalse((self.output / "edgio.yaml").exists())

    def test_converter_that_returns_without_output_aborts_generation(self):
        with patch("scripts.generate_rules.subprocess.run") as convert:
            with self.assertRaisesRegex(ValueError, "ir: missing or empty MRS output"):
                generate(
                    self.root / "source", self.root / "apps.txt", self.root / "irasn.txt",
                    self.output, Path("mihomo"),
                )
        convert.assert_called_once()
        command = convert.call_args.args[0]
        self.assertEqual(command[1:4], ["convert-ruleset", "domain", "text"])
        self.assertFalse(self.output.exists())


if __name__ == "__main__":
    unittest.main()
