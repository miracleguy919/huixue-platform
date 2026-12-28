import unittest
from app import ROOT, PAGES


class Mobile(unittest.TestCase):
    def test_mobile_entry(self):
        page = (ROOT / PAGES["/mobile"][0]).read_text(encoding="utf8")
        self.assertIn("width=device-width", page)
        self.assertIn('id="course"', page)
        self.assertIn("暂无数据", page)
