import unittest
from backend.report import summarize
from app import route


class Report(unittest.TestCase):
    def test_course(self):
        self.assertEqual(route("/api/report", {"course": "spm"}),
                         dict(count=5, absent=1, mean=75.0, pass_rate=80.0, bins=[1, 1, 2, 1]))

    def test_missing_results(self):
        for rows in ([], [{"score": None}]):
            report = summarize(rows)
            self.assertIsNone(report["mean"])
            self.assertIsNone(report["pass_rate"])
            self.assertEqual(report["absent"], len(rows))

    def test_endpoints(self):
        report = summarize([{"score": x} for x in [0, 59, 60, 74, 75, 89, 90, 100]])
        self.assertEqual(report["bins"], [2, 2, 2, 2])
        self.assertEqual(report["pass_rate"], 75.0)

    def test_no_exams(self):
        self.assertEqual(route("/api/report", {"course": "net"})["count"], 0)
