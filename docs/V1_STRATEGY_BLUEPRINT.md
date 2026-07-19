# V1 Trading Bot Blueprint

## Scope

V1 is an intraday, trend-following XAU/USD system. It evaluates completed candles only and initially produces auditable `LONG`, `SHORT`, or `FLAT` signals. It does not send orders.

## Market and session rules

- Instrument: broker-mapped XAU/USD symbol (for example, `XAUUSD` or `XAUUSD.a`); the exact symbol is configuration, not source code.
- Trend timeframe: 1 hour (H1).
- Entry timeframe: 15 minutes (M15).
- Signals only during configured liquid trading hours, excluding the first and last 30 minutes of the weekly market session.
- Block new entries from 30 minutes before to 30 minutes after high-impact USD events. The first implementation accepts event windows from a controlled local/remote calendar feed; if that feed is unavailable, it blocks entries.
- Reject signals when the current spread exceeds a configured maximum.

## Indicators

| Timeframe | Indicator | Purpose |
| --- | --- | --- |
| H1 | EMA 50 and EMA 200 | Directional trend filter |
| H1 | ADX 14 | Avoid weak/ranging regimes |
| M15 | EMA 20 and EMA 50 | Pullback and entry alignment |
| M15 | RSI 14 | Momentum confirmation |
| M15 | ATR 14 | Stop placement and volatility check |

## Long entry — all conditions required

1. The most recently completed H1 candle has EMA 50 above EMA 200.
2. H1 ADX(14) is at least 20.
3. On M15, price has pulled back to or through EMA 20 within the last three completed candles, while EMA 20 remains above EMA 50.
4. The current completed M15 candle closes above EMA 20 and above the preceding M15 candle high.
5. M15 RSI(14) is from 50 to 70 inclusive.
6. ATR is valid and the planned stop distance is between 1.0 and 2.5 ATR.
7. Session, news, spread, exposure, trade-count, and daily-loss checks pass.

## Short entry — all conditions required

1. The most recently completed H1 candle has EMA 50 below EMA 200.
2. H1 ADX(14) is at least 20.
3. On M15, price has pulled back to or through EMA 20 within the last three completed candles, while EMA 20 remains below EMA 50.
4. The current completed M15 candle closes below EMA 20 and below the preceding M15 candle low.
5. M15 RSI(14) is from 30 to 50 inclusive.
6. ATR is valid and the planned stop distance is between 1.0 and 2.5 ATR.
7. Session, news, spread, exposure, trade-count, and daily-loss checks pass.

## Exit and position management specification

- Initial stop: 1.5 × M15 ATR from entry, subject to the market-structure stop being farther away; reject the trade if the stop exceeds 2.5 × ATR.
- Initial target: 2.0 × the final stop distance (2R).
- When unrealised profit reaches 1R, move stop to entry plus/minus a configurable cost buffer.
- When unrealised profit reaches 1.5R, trail the stop by 1.0 × M15 ATR.
- Close any remaining position at the configured session cutoff; do not hold overnight in V1.

## Data flow

```text
Broker/data adapter -> candle validation -> indicators -> strategy rules
  -> risk gate -> signal/audit record -> paper execution (later) -> reporting
```

## Proposed Python modules

```text
xauusd_bot/
  config.py          # typed settings and environment validation
  models.py          # candles, indicators, signals, positions
  data_feed.py       # provider-neutral market data interface
  indicators.py      # deterministic technical calculations
  strategy.py        # V1 completed-candle rules
  risk_manager.py    # position sizing and hard risk gates
  news_filter.py     # high-impact-event blackout checks
  execution.py       # paper broker first; MT5 adapter later
  audit.py           # structured logs and database events
  main.py            # scheduler/orchestrator
tests/
```

## Acceptance gates

1. Unit tests cover all strategy and risk branches.
2. Backtests use completed candles, realistic spreads/slippage, and out-of-sample periods.
3. Paper trading produces reconciled signals, fills, stops, and daily reports.
4. Only then may a separately approved live-execution phase be designed.
