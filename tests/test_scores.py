import unittest
from app import route


class ScoreFilter(unittest.TestCase):
    def test_separate_courses(self):
        data = route("/api/scores", {"course": "spm"})
        self.assertEqual(len(data), 6)
        self.assertEqual({r["course"] for r in data}, {"spm"})

    def test_unknown_course(self):
        self.assertEqual(route("/api/scores", {"course": "unknown"}), [])

    def test_without_filter(self):
        self.assertEqual(len(route("/api/scores", {})), 10)
