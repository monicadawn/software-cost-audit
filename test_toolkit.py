import unittest,csv
from pathlib import Path
from toolkit import analyze
class SampleTest(unittest.TestCase):
    def test_sample(self):
        with (Path(__file__).parent/'sample.csv').open(newline='',encoding='utf-8') as f: rows=list(csv.DictReader(f))
        self.assertEqual(analyze(rows)["potential_monthly_savings"],"125")
