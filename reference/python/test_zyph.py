import json
import os
import unittest

import zyph

VECTORS = os.path.join(os.path.dirname(__file__), "..", "..", "spec", "test-vectors.json")
with open(VECTORS, encoding="utf-8") as f:
    V = json.load(f)


class Conformance(unittest.TestCase):
    def test_spec_version(self):
        self.assertEqual(V["spec_version"], zyph.VERSION)

    def test_encode_vectors(self):
        for row in V["encode"]:
            with self.subTest(row["name"]):
                self.assertEqual(zyph.encode(row["input"]), row["spaced"])
                self.assertEqual(zyph.encode(row["input"], compact=True), row["compact"])

    def test_decode_vectors(self):
        for row in V["decode"]:
            for case in ("lower", "title", "upper"):
                with self.subTest(row["name"], case=case):
                    r = zyph.decode(row["input"], case)
                    self.assertEqual(r.text, row[case])
                    self.assertEqual(r.unmatched, row["unmatched"])


class Properties(unittest.TestCase):
    def test_table_is_a_bijection(self):
        self.assertEqual(len(zyph.MAP), 26)
        self.assertEqual(len(set(zyph.MAP.values())), 26)
        self.assertNotIn(zyph.SPACE_CODE, zyph.MAP.values())

    def test_roundtrip_ascii(self):
        samples = ["Hello World", "ami valo achi", "Call 911 [now]!", "line one\nline two", "a  b"]
        for s in samples:
            for compact in (False, True):
                with self.subTest(s, compact=compact):
                    self.assertEqual(zyph.decode(zyph.encode(s, compact), "lower").text, s.lower())

    def test_roundtrip_is_lossless_modulo_case(self):
        s = "MiXeD Case, 42 [x] \u09ac\u09be\U0001F600"
        self.assertEqual(zyph.decode(zyph.encode(s)).text, s.lower())

    def test_bad_case_argument(self):
        with self.assertRaises(ValueError):
            zyph.decode("00", "shout")


if __name__ == "__main__":
    unittest.main()
