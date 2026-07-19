import tempfile
import unittest
from pathlib import Path

from xauusd_bot.data_feed import CsvCandleFeed


CSV = """timestamp,open,high,low,close,volume
2026-01-01T00:00:00+00:00,100,102,99,101,10
2026-01-01T00:15:00+00:00,101,103,100,102,20
"""


class CsvCandleFeedTests(unittest.TestCase):
    def test_loads_valid_completed_candles(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "candles.csv"
            path.write_text(CSV, encoding="utf-8")
            candles = CsvCandleFeed(path).fetch_completed_candles("M15", 10)
        self.assertEqual(len(candles), 2)
        self.assertEqual(candles[-1].close, 102.0)

    def test_rejects_unordered_timestamps(self) -> None:
        unordered = CSV.replace("2026-01-01T00:15:00+00:00", "2025-12-31T23:45:00+00:00")
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "candles.csv"
            path.write_text(unordered, encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "strictly increasing"):
                CsvCandleFeed(path).fetch_completed_candles("M15", 10)


if __name__ == "__main__":
    unittest.main()
