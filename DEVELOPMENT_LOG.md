# Development Log

This is the persistent record of project decisions, completed work, verification, and next actions. Update it with every material change.

## Project status

| Field | Value |
| --- | --- |
| Project | XAU/USD Intelligent Trading Bot |
| Current phase | Phase 1 — Market Analysis Engine |
| Current task | Phase 1.1 — Analysis-engine foundation |
| Trading mode | Analysis only |
| Live trading enabled | No |

## 2026-07-19 — Phase 0.1 started

### Decisions recorded

- Instrument: XAU/USD.
- Development language: Python.
- Target execution environment: MetaTrader 5 on a cloud VPS.
- Development sequence: analysis, strategy, backtest, paper trading, then restricted live trading.
- V1 trading style: intraday trend-following with a 1-hour trend filter and 15-minute entries.
- V1 risk assumption: 0.5% account equity per trade, 1.5% daily loss stop, maximum three entries per day, and one XAU/USD position at a time.
- V1 is analysis-only; execution integration is deliberately deferred.

### Artefacts added

- `README.md`
- `docs/V1_STRATEGY_BLUEPRINT.md`
- `docs/RISK_POLICY.md`
- `xauusd_bot/config.py` — validated V1 configuration.
- `xauusd_bot/models.py` — immutable candle, market-state, and signal contracts.
- `xauusd_bot/indicators.py` — EMA, RSI, ATR, and ADX implementations.
- `xauusd_bot/risk_manager.py` — fail-closed entry gate and risk amount calculation.
- `xauusd_bot/strategy.py` — completed-candle V1 signal evaluation; no execution capability.
- `xauusd_bot/data_feed.py` — provider-neutral feed contract and strict local CSV loader.
- `xauusd_bot/audit.py` — append-only JSONL audit log.
- `xauusd_bot/main.py` — local completed-candle validation command.
- `examples/xauusd_m15_sample.csv` — small non-market sample to demonstrate the data format.
- `tests/` — deterministic indicator and risk-control tests.

### Verification

- `python -m unittest discover -s tests -v` passes: 9 tests.
- The local CSV command validated the included four-candle sample and wrote a structured audit event.
- No live trading, broker connection, or external account access is included.

### Next action

Create an analysis runner that combines validated H1 and M15 historical data with market-state inputs and emits an auditable `LONG`, `SHORT`, or `FLAT` result. After that, prepare a realistic historical-data import process for backtesting.
