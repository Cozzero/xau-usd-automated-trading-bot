from collections.abc import Sequence

from .models import Candle


def _require(values: Sequence[float], length: int) -> None:
    if len(values) < length:
        raise ValueError(f"need at least {length} values")


def ema(values: Sequence[float], period: int) -> list[float]:
    _require(values, period)
    result = [sum(values[:period]) / period]
    multiplier = 2 / (period + 1)
    for value in values[period:]:
        result.append((value - result[-1]) * multiplier + result[-1])
    return result


def true_ranges(candles: Sequence[Candle]) -> list[float]:
    if len(candles) < 2:
        raise ValueError("need at least two candles")
    result: list[float] = []
    for index, candle in enumerate(candles):
        if index == 0:
            result.append(candle.high - candle.low)
        else:
            previous_close = candles[index - 1].close
            result.append(max(candle.high - candle.low, abs(candle.high - previous_close), abs(candle.low - previous_close)))
    return result


def atr(candles: Sequence[Candle], period: int) -> list[float]:
    ranges = true_ranges(candles)
    _require(ranges, period)
    result = [sum(ranges[:period]) / period]
    for value in ranges[period:]:
        result.append(((result[-1] * (period - 1)) + value) / period)
    return result


def adx(candles: Sequence[Candle], period: int) -> list[float]:
    """Wilder's Average Directional Index, aligned to completed candles."""
    if len(candles) < 2 * period + 1:
        raise ValueError(f"need at least {2 * period + 1} candles")
    plus_dm: list[float] = []
    minus_dm: list[float] = []
    for previous, current in zip(candles, candles[1:]):
        up_move = current.high - previous.high
        down_move = previous.low - current.low
        plus_dm.append(up_move if up_move > down_move and up_move > 0 else 0.0)
        minus_dm.append(down_move if down_move > up_move and down_move > 0 else 0.0)
    ranges = true_ranges(candles)[1:]
    smoothed_tr = sum(ranges[:period])
    smoothed_plus = sum(plus_dm[:period])
    smoothed_minus = sum(minus_dm[:period])
    dx_values: list[float] = []
    for index in range(period, len(ranges)):
        if index > period:
            smoothed_tr = smoothed_tr - smoothed_tr / period + ranges[index]
            smoothed_plus = smoothed_plus - smoothed_plus / period + plus_dm[index]
            smoothed_minus = smoothed_minus - smoothed_minus / period + minus_dm[index]
        plus_di = 100 * smoothed_plus / smoothed_tr if smoothed_tr else 0.0
        minus_di = 100 * smoothed_minus / smoothed_tr if smoothed_tr else 0.0
        denominator = plus_di + minus_di
        dx_values.append(100 * abs(plus_di - minus_di) / denominator if denominator else 0.0)
    _require(dx_values, period)
    result = [sum(dx_values[:period]) / period]
    for value in dx_values[period:]:
        result.append(((result[-1] * (period - 1)) + value) / period)
    return result


def rsi(values: Sequence[float], period: int) -> list[float]:
    _require(values, period + 1)
    changes = [values[i] - values[i - 1] for i in range(1, len(values))]
    gains = [max(change, 0.0) for change in changes]
    losses = [max(-change, 0.0) for change in changes]
    average_gain = sum(gains[:period]) / period
    average_loss = sum(losses[:period]) / period
    result = [_rsi_value(average_gain, average_loss)]
    for gain, loss in zip(gains[period:], losses[period:]):
        average_gain = ((average_gain * (period - 1)) + gain) / period
        average_loss = ((average_loss * (period - 1)) + loss) / period
        result.append(_rsi_value(average_gain, average_loss))
    return result


def _rsi_value(average_gain: float, average_loss: float) -> float:
    if average_loss == 0:
        return 100.0
    return 100 - (100 / (1 + average_gain / average_loss))
