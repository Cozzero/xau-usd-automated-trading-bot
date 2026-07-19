# XAU/USD Intelligent Trading Bot

An analysis-first Python project for researching, testing, paper trading, and—only after validation—executing a conservative XAU/USD strategy through MetaTrader 5.

## Development order

1. Define strategy requirements
2. Build a market-analysis engine
3. Implement and test strategy rules
4. Backtest with historical data
5. Paper trade and monitor execution
6. Consider restricted live trading after acceptance criteria are met

The project currently has no broker credentials, broker connection, or live-order functionality.

## Current local-data command

After obtaining a completed-candle CSV with `timestamp,open,high,low,close[,volume]`, validate it and create an audit record:

```powershell
python -m xauusd_bot.main path\\to\\xauusd_m15.csv --timeframe M15
```

This command validates data only; it neither connects to a broker nor sends orders.

## Documents

- [V1 strategy blueprint](docs/V1_STRATEGY_BLUEPRINT.md)
- [Development log](DEVELOPMENT_LOG.md)
- [Risk policy](docs/RISK_POLICY.md)

## Safety boundary

This software is for research and testing. It does not promise profitability and must not place real orders until the paper-trading acceptance criteria have been met and the operator explicitly enables live trading.
