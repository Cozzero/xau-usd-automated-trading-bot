"""Command-line validation of local historical candle files; no trade execution."""

import argparse
from pathlib import Path

from .audit import JsonlAuditLog
from .data_feed import CsvCandleFeed


def main() -> None:
    parser = argparse.ArgumentParser(description="Validate completed XAU/USD OHLCV CSV data.")
    parser.add_argument("csv_file", type=Path, help="CSV with timestamp,open,high,low,close[,volume]")
    parser.add_argument("--timeframe", default="M15", choices=("M15", "H1"))
    parser.add_argument("--limit", type=int, default=500)
    parser.add_argument("--audit-file", type=Path, default=Path("logs/audit.jsonl"))
    args = parser.parse_args()

    candles = CsvCandleFeed(args.csv_file).fetch_completed_candles(args.timeframe, args.limit)
    JsonlAuditLog(args.audit_file).write(
        "candles_validated",
        source=str(args.csv_file),
        timeframe=args.timeframe,
        candles=len(candles),
        first_timestamp=candles[0].timestamp,
        last_timestamp=candles[-1].timestamp,
    )
    print(f"Validated {len(candles)} {args.timeframe} candles: {candles[0].timestamp} to {candles[-1].timestamp}")


if __name__ == "__main__":
    main()
