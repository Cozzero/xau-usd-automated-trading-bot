"""Provider-neutral candle ingestion. V1 supports validated local CSV files."""

import csv
from collections.abc import Iterable, Sequence
from datetime import datetime
from pathlib import Path
from typing import Protocol

from .models import Candle


class CandleFeed(Protocol):
    def fetch_completed_candles(self, timeframe: str, limit: int) -> Sequence[Candle]: ...


class CsvCandleFeed:
    """Reads completed OHLCV candles from a CSV file without network access."""

    required_columns = {"timestamp", "open", "high", "low", "close"}

    def __init__(self, path: str | Path) -> None:
        self.path = Path(path)

    def fetch_completed_candles(self, timeframe: str, limit: int) -> Sequence[Candle]:
        if limit < 1:
            raise ValueError("limit must be positive")
        if not self.path.is_file():
            raise FileNotFoundError(f"candle file not found: {self.path}")
        with self.path.open("r", newline="", encoding="utf-8") as handle:
            reader = csv.DictReader(handle)
            if reader.fieldnames is None or not self.required_columns.issubset(reader.fieldnames):
                raise ValueError(f"CSV must contain: {', '.join(sorted(self.required_columns))}")
            candles = [_row_to_candle(row, row_number) for row_number, row in enumerate(reader, start=2)]
        validate_candles(candles)
        return candles[-limit:]


def _row_to_candle(row: dict[str, str | None], row_number: int) -> Candle:
    try:
        timestamp = datetime.fromisoformat(_required(row, "timestamp").replace("Z", "+00:00"))
        return Candle(
            timestamp=timestamp,
            open=float(_required(row, "open")),
            high=float(_required(row, "high")),
            low=float(_required(row, "low")),
            close=float(_required(row, "close")),
            volume=float(row.get("volume") or 0),
        )
    except (TypeError, ValueError) as error:
        raise ValueError(f"invalid candle at CSV row {row_number}: {error}") from error


def _required(row: dict[str, str | None], column: str) -> str:
    value = row.get(column)
    if value is None or not value.strip():
        raise ValueError(f"missing {column}")
    return value


def validate_candles(candles: Iterable[Candle]) -> None:
    """Reject empty, unordered, or duplicate completed-candle series."""
    previous: Candle | None = None
    count = 0
    for candle in candles:
        count += 1
        if previous is not None and candle.timestamp <= previous.timestamp:
            raise ValueError("candle timestamps must be strictly increasing")
        previous = candle
    if count == 0:
        raise ValueError("no candles supplied")
