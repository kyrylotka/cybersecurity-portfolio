import unittest, json
from pathlib import Path
from analyze import analyze

class Tests(unittest.TestCase):
    def test_all_cases(self):
        for case in json.loads(Path(__file__).with_name("cases.json").read_text()):
            with self.subTest(case=case["id"]):
                self.assertEqual(analyze(case), ["boundary", "high"])
    def test_empty(self):
        self.assertEqual(analyze({"records": [], "threshold": 1}), [])

if __name__ == "__main__":
    unittest.main()
