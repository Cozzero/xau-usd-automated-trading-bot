from .config import StrategyConfig
from .models import MarketSnapshot


def entry_permitted(snapshot: MarketSnapshot, config: StrategyConfig) -> tuple[bool, tuple[str, ...]]:
    reasons: list[str] = []
    if not snapshot.session_open:
        reasons.append("session is closed")
    if not snapshot.news_clear:
        reasons.append("news blackout active or calendar unavailable")
    if snapshot.spread > config.max_spread:
        reasons.append("spread exceeds maximum")
    if snapshot.open_positions >= config.max_open_positions:
        reasons.append("maximum open positions reached")
    if snapshot.entries_today >= config.max_trades_per_day:
        reasons.append("daily entry limit reached")
    if snapshot.start_of_day_equity <= 0:
        reasons.append("invalid start-of-day equity")
    elif snapshot.realised_loss_today >= snapshot.start_of_day_equity * config.daily_loss_limit:
        reasons.append("daily loss limit reached")
    return not reasons, tuple(reasons)


def risk_amount(equity: float, config: StrategyConfig) -> float:
    if equity <= 0:
        raise ValueError("equity must be positive")
    return equity * config.risk_per_trade

