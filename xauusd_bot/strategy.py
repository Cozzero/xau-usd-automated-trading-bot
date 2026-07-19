from collections.abc import Sequence

from .config import StrategyConfig
from .indicators import adx, atr, ema, rsi
from .models import Candle, MarketSnapshot, Side, Signal
from .risk_manager import entry_permitted


def evaluate(h1: Sequence[Candle], m15: Sequence[Candle], snapshot: MarketSnapshot, config: StrategyConfig) -> Signal:
    """Evaluate completed H1/M15 candles. It never executes an order."""
    needed_h1 = max(config.h1_slow_ema, 2 * config.adx_period + 1)
    needed_m15 = max(config.m15_slow_ema, config.rsi_period + 1, config.atr_period + 1, 4)
    if len(h1) < needed_h1 or len(m15) < needed_m15:
        return Signal(Side.FLAT, ("insufficient completed candle history",))

    allowed, gate_reasons = entry_permitted(snapshot, config)
    if not allowed:
        return Signal(Side.FLAT, gate_reasons)

    h1_closes = [c.close for c in h1]
    m15_closes = [c.close for c in m15]
    h1_fast = ema(h1_closes, config.h1_fast_ema)[-1]
    h1_slow = ema(h1_closes, config.h1_slow_ema)[-1]
    h1_adx = adx(h1, config.adx_period)[-1]
    m15_fast_values = ema(m15_closes, config.m15_fast_ema)
    m15_slow_values = ema(m15_closes, config.m15_slow_ema)
    m15_fast, m15_slow = m15_fast_values[-1], m15_slow_values[-1]
    current, previous = m15[-1], m15[-2]
    current_rsi = rsi(m15_closes, config.rsi_period)[-1]
    current_atr = atr(m15, config.atr_period)[-1]

    long_pullback = any(c.low <= average for c, average in zip(m15[-4:-1], m15_fast_values[-4:-1]))
    short_pullback = any(c.high >= average for c, average in zip(m15[-4:-1], m15_fast_values[-4:-1]))
    if h1_fast > h1_slow and h1_adx >= config.min_adx and m15_fast > m15_slow and long_pullback and current.close > m15_fast and current.close > previous.high and 50 <= current_rsi <= 70:
        stop = current.close - config.initial_stop_atr_multiple * current_atr
        return Signal(Side.LONG, ("H1 trend", "M15 pullback", "bullish confirmation", "RSI confirmation"), current.close, stop, current.close + config.target_r_multiple * (current.close - stop))
    if h1_fast < h1_slow and h1_adx >= config.min_adx and m15_fast < m15_slow and short_pullback and current.close < m15_fast and current.close < previous.low and 30 <= current_rsi <= 50:
        stop = current.close + config.initial_stop_atr_multiple * current_atr
        return Signal(Side.SHORT, ("H1 trend", "M15 pullback", "bearish confirmation", "RSI confirmation"), current.close, stop, current.close - config.target_r_multiple * (stop - current.close))
    return Signal(Side.FLAT, ("strategy conditions not aligned",))
