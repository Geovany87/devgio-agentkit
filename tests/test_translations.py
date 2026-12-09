"""The Spanish references stay faithful to their English originals (issue #2)."""

import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
REFERENCES = ROOT / "skills" / "devgio-agentkit" / "references"
SPANISH = REFERENCES / "es"

URL = re.compile(r"https?://[^\s)]+")
DATE = re.compile(r"\b\d{4}-\d{2}-\d{2}\b")
TAG = re.compile(r"\b(V[123]|EST|UNVERIFIED)\b")


def counts(pattern, text):
    result = {}
    for value in pattern.findall(text):
        result[value] = result.get(value, 0) + 1
    return result


class SpanishReferences(unittest.TestCase):
    def test_each_translation_keeps_sources_dates_and_tags(self):
        for translated in sorted(SPANISH.glob("*.md")):
            original = REFERENCES / translated.name
            with self.subTest(translation=translated.name):
                self.assertTrue(original.exists(), f"{translated.name}: no English original")
                english = original.read_text(encoding="utf-8")
                spanish = translated.read_text(encoding="utf-8")
                self.assertEqual(set(URL.findall(english)), set(URL.findall(spanish)),
                                 "source URLs must stay unchanged")
                self.assertEqual(set(DATE.findall(english)), set(DATE.findall(spanish)),
                                 "dates must stay unchanged")
                for tag, count in counts(TAG, english).items():
                    self.assertGreaterEqual(counts(TAG, spanish).get(tag, 0), count,
                                            f"confidence tag {tag} lost")
                self.assertIn(f"es/{translated.name}", english,
                              "the English reference must link to its translation")


if __name__ == "__main__":
    unittest.main()
