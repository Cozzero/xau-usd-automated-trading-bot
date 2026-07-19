from dataclasses import dataclass


@dataclass(frozen=True)
class StrategyConfig:
    """V1 settings. Values are deliberately explicit and testable."""

    symbol: str = "XAUUSD"
    h1_fast_ema: int = 50
    h1_slow_ema: int = 200
    m15_fast_ema: int = 20
    m15_slow_ema: int = 50
    rsi_period: int = 14
    atr_period: int = 14
    adx_period: int = 14
    min_adx: float = 20.0
    max_spread: float = 0.50
    risk_per_trade: float = 0.005
    daily_loss_limit: float = 0.015
    max_trades_per_day: int = 3
    max_open_positions: int = 1
    min_reward_to_risk: float = 1.5
    target_r_multiple: float = 2.0
    initial_stop_atr_multiple: float = 1.5

    def __post_init__(self) -> None:
        if not 0 < self.risk_per_trade <= 0.01:
            raise ValueError("risk_per_trade must be greater than 0 and at most 1%")
        if self.max_trades_per_day < 1 or self.max_open_positions < 1:
            raise ValueError("trade and position limits must be positive")
        if self.max_spread <= 0 or self.initial_stop_atr_multiple <= 0:
            raise ValueError("spread and ATR multiplier must be positive")

