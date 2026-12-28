import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parents[1] / "src"))

from dashboard import alert, build_report, generate, vigilance


class TestDashboard(unittest.TestCase):
    def test_generate(self) -> None:
        data = generate()
        self.assertEqual(len(data), 12)
        self.assertTrue(all(len(months) == 12 for months in data.values()))

    def test_vigilance_and_report(self) -> None:
        data = generate()
        scores = [vigilance(months) for months in data.values()]
        self.assertTrue(all(0 <= score <= 100 for score in scores))
        self.assertIn("Indicateurs sociaux", build_report(data))
        self.assertIn("stable", alert(0))


if __name__ == "__main__":
    unittest.main()
