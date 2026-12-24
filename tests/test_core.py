import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'src'))
import unittest
from soc_case_sla.core import analyze

class TestCaseSla(unittest.TestCase):
    def test_breaches(self):
        r = analyze({"reference_time":"2026-12-24T12:00:00","cases":[
            {"id":"C1","priority":"P1","created":"2026-12-24T08:00:00","first_response":"2026-12-24T09:00:00","resolved":"2026-12-24T20:00:00"},
            {"id":"C2","priority":"P3","created":"2026-12-24T08:00:00","first_response":"2026-12-24T09:00:00","resolved":"2026-12-24T12:00:00"}]})
        self.assertEqual(r["response_breaches"], ["C1"])
        self.assertEqual(r["resolution_breaches"], ["C1"])
        self.assertEqual(r["response_compliance_percent"], 50.0)
    def test_open_case_ageing_breach(self):
        r = analyze({"reference_time":"2026-12-24T12:00:00","cases":[
            {"id":"C1","priority":"P1","created":"2026-12-23T08:00:00","first_response":"2026-12-23T08:10:00","resolved":""}]})
        self.assertEqual(r["resolution_breaches"], ["C1"])
        self.assertEqual(r["open_cases"], ["C1"])
if __name__ == "__main__":
    unittest.main()
