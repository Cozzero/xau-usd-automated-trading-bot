import unittest
from datetime import datetime, timedelta

from xauusd_bot.indicators import adx, atr, ema, rsi
from xauusd_bot.models import Candle


def candles(count: int) -> list[Candle]:
    start = datetime(2026, 1, 1)
    return [Candle(start + timedelta(minutes=15 * i), 100 + i, 101 + i, 99 + i, 100.5 + i) for i in range(count)]


class IndicatorTests(unittest.TestCase):
    def test_ema_uses_seeded_smoothing(self) -> None:
        self.assertEqual(ema([1, 2, 3, 4], 3), [2.0, 3.0])

    def test_atr_and_adx_return_positive_values(self) -> None:
        series = candles(40)
        self.assertGreater(atr(series, 14)[-1], 0)
        self.assertGreaterEqual(adx(series, 14)[-1], 0)

    def test_rsi_of_rising_prices_is_high(self) -> None:
        self.assertEqual(rsi(list(range(1, 20)), 14)[-1], 100.0)


if __name__ == "__main__":
    unittest.main()
