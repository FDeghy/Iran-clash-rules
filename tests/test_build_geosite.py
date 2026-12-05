from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
import unittest


BUILDER = Path(__file__).resolve().parents[1] / "scripts" / "build_geosite.py"


def field(number, payload):
    # The fixture fields are small enough for a single-byte key and length.
    return bytes([(number << 3) | 2, len(payload)]) + payload


def site(code, domain):
    return field(1, field(1, code.encode()) + field(2, field(2, domain.encode())))


class BuildGeoSiteTests(unittest.TestCase):
    def setUp(self):
        work = TemporaryDirectory()
        self.addCleanup(work.cleanup)
        root = Path(work.name)
        self.compact, self.full, self.output = (root / f"{name}.dat" for name in ("ir", "full", "out"))
        self.iran = b"".join(site(code, "example.ir") for code in ("IR", "CATEGORY-IR", "IR-DOMAINS", "SANCTIONED"))
        self.cn = site("CN", "example.cn")
        self.compact.write_bytes(self.iran)
        self.full.write_bytes(site("US", "example.us") + self.cn)

    def build(self):
        return subprocess.run(
            [sys.executable, BUILDER, self.compact, self.full, self.output],
            capture_output=True, text=True,
        )

    def test_keeps_iran_bundle_and_appends_only_cn(self):
        result = self.build()
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(self.output.read_bytes(), self.iran + self.cn)

        self.compact.write_bytes(self.iran + self.cn)
        result = self.build()
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(self.output.read_bytes(), self.iran + self.cn)

    def test_missing_cn_or_invalid_source_fails(self):
        cases = ((site("US", "example.us"), "missing category CN"), (self.cn[:-1], "truncated field"))
        for data, message in cases:
            with self.subTest(message=message):
                self.full.write_bytes(data)
                result = self.build()
                self.assertNotEqual(result.returncode, 0)
                self.assertIn(message, result.stderr)
                self.assertFalse(self.output.exists())


if __name__ == "__main__":
    unittest.main()
