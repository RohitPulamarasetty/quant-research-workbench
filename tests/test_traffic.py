"""Verify that unavailable visitor counts cannot become published numbers."""
import unittest
from scripts.update_traffic import snapshot


class TrafficTests(unittest.TestCase):
    def test_dated_snapshot(self) -> None:
        source = "before<!-- traffic:start -->old<!-- traffic:end -->after"
        result = snapshot(source, 25, "2026-11-28")
        self.assertIn("25 (retrieved 2026-11-28 UTC)", result)
        self.assertTrue(result.startswith("before"))
        self.assertTrue(result.endswith("after"))

    def test_reject_missing_or_invalid_count(self) -> None:
        for count in (-1, None, True):
            with self.subTest(count=count), self.assertRaises(ValueError):
                snapshot("<!-- traffic:start --><!-- traffic:end -->", count, "2026-11-28")
        with self.assertRaises(ValueError):
            snapshot("unmarked README", 0, "2026-11-28")
