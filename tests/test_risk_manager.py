import unittest

from xauusd_bot.config import StrategyConfig
from xauusd_bot.models import MarketSnapshot
from xauusd_bot.risk_manager import entry_permitted, risk_amount


def snapshot(**changes: object) -> MarketSnapshot:
    values: dict[str, object] = dict(spread=0.2, news_clear=True, session_open=True, open_positions=0, entries_today=0, realised_loss_today=0.0, start_of_day_equity=10_000.0)
    values.update(changes)
    return MarketSnapshot(**values)  # type: ignore[arg-type]


class RiskManagerTests(unittest.TestCase):
    def test_permits_clean_market(self) -> None:
        self.assertEqual(entry_permitted(snapshot(), StrategyConfig()), (True, ()))

    def test_rejects_daily_loss_limit(self) -> None:
        permitted, reasons = entry_permitted(snapshot(realised_loss_today=150), StrategyConfig())
        self.assertFalse(permitted)
        self.assertIn("daily loss limit reached", reasons)

    def test_risk_amount(self) -> None:
        self.assertEqual(risk_amount(10_000, StrategyConfig()), 50.0)


if __name__ == "__main__":
    unittest.main()
