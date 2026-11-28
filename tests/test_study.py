"""Financial invariants and the user-facing offline workflow."""
import json
import subprocess
import sys
import unittest
from datetime import date
from decimal import Decimal
from pathlib import Path
from tempfile import TemporaryDirectory

from quant_research_hub.analytics import summarize
from quant_research_hub.data import Close, CsvProvider

SAMPLE = Path(__file__).resolve().parents[1] / "datasets" / "samples"


class StudyTests(unittest.TestCase):
    def setUp(self) -> None:
        self.bars = CsvProvider(SAMPLE / "closes.csv", SAMPLE / "sessions.txt").history()

    def test_financial_identity(self) -> None:
        report = summarize(self.bars, 1)
        self.assertEqual(list(map(Decimal, report["returns"].values())),
                         [Decimal(".1"), Decimal("-.2"), Decimal(".125")])
        self.assertEqual(Decimal(report["maximum_drawdown"]), Decimal("-.2"))
        self.assertEqual(Decimal(report["cumulative_price_return"]), Decimal("-.01"))
        self.assertAlmostEqual(float(report["annualized_sample_volatility"]), 0.1808545, places=5)

    def test_volatility_scaling(self) -> None:
        base = Decimal(summarize(self.bars, 1)["annualized_sample_volatility"])
        self.assertEqual(Decimal(summarize(self.bars, 4)["annualized_sample_volatility"]), 2 * base)

    def test_validation(self) -> None:
        for bars, periods in [(self.bars, 0), (self.bars[:2], 252),
                             (self.bars[::-1], 252), (self.bars, True)]:
            with self.subTest(periods=periods), self.assertRaises(ValueError):
                summarize(bars, periods)

    def test_prefix_returns_are_point_in_time(self) -> None:
        later = self.bars + (Close(date(2024, 1, 10), Decimal(900)),)
        before = summarize(self.bars, 252)["returns"]
        after = summarize(later, 252)["returns"]
        self.assertEqual(before, {key: after[key] for key in before})

    def test_reject_bad_data(self) -> None:
        data = (SAMPLE / "closes.csv").read_text()
        with TemporaryDirectory() as tmp:
            prices = Path(tmp) / "prices.csv"
            for replacement in ["", "2024-01-07,88\n", "2024-01-05,88\n",
                                "2024-01-08,NaN\n", "2024-01-08,0\n",
                                "2024-01-08,wrong\n", "2024-01-08T17:00:00Z,88\n"]:
                with self.subTest(replacement=replacement), self.assertRaises(ValueError):
                    prices.write_text(data.replace("2024-01-08,88\n", replacement))
                    CsvProvider(prices, SAMPLE / "sessions.txt").history()

    def test_cli_offline(self) -> None:
        run = subprocess.run([sys.executable, "-m", "quant_research_hub"],
                             capture_output=True, text=True, check=True)
        report = json.loads(run.stdout)
        self.assertEqual(report["sessions"], 4)
        self.assertIn("synthetic", report["source"])
        self.assertEqual(len(report["prices_sha256"]), 64)
