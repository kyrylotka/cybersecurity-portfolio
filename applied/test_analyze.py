import unittest
from analyze import analyze, load

class CorrelationTests(unittest.TestCase):
    def test_cases(self):
        for c in load():
            with self.subTest(case=c['id']):
                self.assertEqual(analyze(c), [{'entity':'case-A','minutes':list(range(len(c['pattern'])))}])
    def test_empty(self):
        for c in load():
            self.assertEqual(analyze(dict(c, events=[])), [])
    def test_zero_window(self):
        for c in load():
            self.assertEqual(analyze(c, window=0), [])

if __name__ == '__main__':
    unittest.main()
