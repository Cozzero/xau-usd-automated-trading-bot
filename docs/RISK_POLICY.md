# V1 Risk Policy

## Hard limits

| Control | V1 setting |
| --- | --- |
| Risk per trade | 0.5% of account equity |
| Daily realised-loss limit | 1.5% of start-of-day equity |
| Simultaneous XAU/USD positions | 1 |
| Entries per trading day | 3 |
| Stop loss | Required on every position |
| Take profit | Required on every position |
| Minimum planned reward/risk | 1.5:1 |

## Operational controls

- No new signal may be acted on when a daily limit is reached.
- No entry is valid if broker spread exceeds the configured maximum.
- No entry is valid during the configured blackout window around high-impact USD news.
- Position size must be calculated from entry price, stop distance, account equity, and instrument contract specifications; it must never be a fixed lot by default.
- The system must fail closed: missing market data, stale prices, invalid stop distances, or unavailable account information prevent a trade decision.

## Before live trading

Live trading remains disabled until backtesting and paper trading have documented: sufficient trade count, realistic costs, bounded drawdown, operational reliability, and explicit operator approval.
