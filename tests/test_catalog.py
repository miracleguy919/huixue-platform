import unittest
from app import route


class Catalog(unittest.TestCase):
    def test_keyword_and_course(self):
        def ids(code, term):
            found = route("/api/questions", {"course": code, "q": term})
            return [q["id"] for q in found]
        self.assertEqual(ids("net", " tcp "), ["Q04"])
        self.assertEqual(ids("spm", "tcp"), [])
        self.assertEqual(ids("spm", "变更"), ["Q02"])

    def test_empty_query(self):
        self.assertEqual(len(route("/api/questions", {})), 4)
