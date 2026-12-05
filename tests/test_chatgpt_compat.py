"""Compatibility smoke tests for the six standard-library YouTube helpers.

Use only synthetic examples. No network, credentials, publication or paid API calls.
"""
from pathlib import Path
import json
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]


def helper(tool, *args):
    p = ROOT / "skills" / tool / {
        "yt-script": "hookscore.py",
        "yt-package": "title.py",
        "yt-edit": "deadair.py",
        "yt-chapters": "chapters.py",
        "yt-retention": "retention.py",
        "yt-viral": "swipe.py",
    }[tool]
    proc = subprocess.run(
        [sys.executable, str(p), *map(str, args)],
        capture_output=True, text=True, check=False,
        timeout=15,
    )
    if proc.returncode:
        raise AssertionError(f"{p.name}: {proc.stderr}\n{proc.stdout}")
    return json.loads(proc.stdout)


class ChatGPTCompatibilityTests(unittest.TestCase):
    def test_script_scores_reproducible_hook(self):
        data = helper("yt-script", "--hook",
                      "You lose $100 a week when your product videos start with a logo.",
                      "--json")
        self.assertEqual(len(data), 1)
        self.assertIn("verdict", data[0])
        self.assertIn("properties", data[0])

    def test_package_flags_four_word_thumbnail(self):
        data = helper("yt-package", "--title", "Why viewers leave in 8 seconds",
                      "--thumb", "FOUR DIFFERENT THUMBNAIL WORDS", "--json")
        self.assertTrue(any(kind == "thumb-length" for kind, _ in data[0]["issues"]))

    def test_edit_flags_real_gaps_and_filler(self):
        transcript = """1
00:00:00,000 --> 00:00:01,000
A verified opening line.

2
00:00:03,000 --> 00:00:04,000
Um.

3
00:00:05,000 --> 00:00:07,000
Here is the product.

4
00:00:09,000 --> 00:00:11,000
Now you see its shape.
"""
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "sample.srt"
            path.write_text(transcript, encoding="utf-8")
            data = helper("yt-edit", path, "--json")
        kinds = {row["kind"] for row in data["cuts"]}
        self.assertIn("DEAD", kinds)
        self.assertIn("FILLER", kinds)
        self.assertGreaterEqual(data["out"], 0)

    def test_chapters_validates_first_boundary(self):
        cues = []
        for n in range(12):
            start = n * 15
            end = start + 5
            cues.append(
                f"{n+1}\n00:{start//60:02d}:{start%60:02d},000 --> "
                f"00:{end//60:02d}:{end%60:02d},000\n"
                f"Topic {n} proof and examples.\n"
            )
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "chapters.srt"
            path.write_text("\n".join(cues), encoding="utf-8")
            data = helper("yt-chapters", path, "--target", "5", "--json")
        self.assertTrue(data["valid"])
        self.assertEqual(data["chapters"][0]["start"], 0)
        self.assertGreaterEqual(len(data["chapters"]), 3)

    def test_retention_reads_real_numeric_rows(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "retention.csv"
            path.write_text("Position,Still watching\n" + "\n".join(
                f"{x},{100 - x * 0.4}" for x in range(0, 101, 10)
            ), encoding="utf-8")
            data = helper("yt-retention", path, "--duration", "100", "--json")
        self.assertEqual(data["points"], 11)
        self.assertIn("cliffs", data)

    def test_viral_uses_channel_median(self):
        rows = [
            {"channel": "Sample Channel", "title": f"Example {n}",
             "views": views, "url": f"https://example.test/{n}"}
            for n, views in enumerate((100, 100, 100, 100, 1000))
        ]
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "collected.json"
            path.write_text(json.dumps(rows), encoding="utf-8")
            data = helper("yt-viral", path, "--min", "2.0", "--json")
        self.assertEqual(len(data["outliers"]), 1)
        self.assertEqual(data["outliers"][0]["multiple"], 10.0)


if __name__ == "__main__":
    unittest.main()
