from dataclasses import dataclass
from datetime import datetime
from enum import Enum


class Side(str, Enum):
    LONG = "LONG"
    SHORT = "SHORT"
    FLAT = "FLAT"


@dataclass(frozen=True)
class Candle:
    timestamp: datetime
    open: float
    high: float
    low: float
    close: float
    volume: float = 0.0

    def __post_init__(self) -> None:
        if self.high < max(self.open, self.close) or self.low > min(self.open, self.close):
            raise ValueError("candle OHLC values are inconsistent")
        if self.high < self.low:
            raise ValueError("candle high cannot be below low")


@dataclass(frozen=True)
class MarketSnapshot:
    spread: float
    news_clear: bool
    session_open: bool
    open_positions: int
    entries_today: int
    realised_loss_today: float
    start_of_day_equity: float


@dataclass(frozen=True)
class Signal:
    side: Side
    reasons: tuple[str, ...]
    entry: float | None = None
    stop_loss: float | None = None
    take_profit: float | None = None

