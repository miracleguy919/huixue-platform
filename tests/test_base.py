import unittest
from app import route, VERSION, ROOT, PAGES


class Baseline(unittest.TestCase):
    def test_health(self):
        self.assertEqual(route("/api/health", {}), {"status": "ok", "version": VERSION})

    def test_course_links(self):
        for path in ("/api/scores", "/api/questions"):
            self.assertTrue(route(path, {}))
            for row in route(path, {}):
                self.assertIn(row["course"], route("/api/courses", {}))

    def test_public_files(self):
        for name, _ in PAGES.values():
            self.assertTrue((ROOT / name).is_file())
        self.assertIsNone(route("/unknown", {}))
