"""Descriptive price-return statistics for a validated single-asset series."""
from decimal import Decimal
from statistics import stdev
from .data import Close


def summarize(bars: tuple[Close, ...], periods: int) -> dict:
    """Calculate simple returns, sample volatility and signed maximum drawdown.

    Volatility scales sample standard deviation by sqrt(periods) and assumes
    equally spaced trading sessions and uncorrelated returns for scaling.
    """
    if isinstance(periods, bool) or not isinstance(periods, int) or periods < 1:
        raise ValueError("Periods per year must be a positive integer")
    if len(bars) < 3:
        raise ValueError("Sample volatility requires at least three closes")
    if any(not bar.price.is_finite() or bar.price <= 0 for bar in bars):
        raise ValueError("Prices must be finite and positive")
    if any(left.session >= right.session for left, right in zip(bars, bars[1:])):
        raise ValueError("Session dates must increase")
    returns = [right.price / left.price - 1 for left, right in zip(bars, bars[1:])]
    peak = bars[0].price
    drawdown = Decimal(0)
    for bar in bars:
        peak = max(peak, bar.price)
        drawdown = min(drawdown, bar.price / peak - 1)
    return {
        "sessions": len(bars),
        "periods_per_year": periods,
        "returns": {bar.session.isoformat(): str(value)
                    for bar, value in zip(bars[1:], returns)},
        "cumulative_price_return": str(bars[-1].price / bars[0].price - 1),
        "annualized_sample_volatility": str(stdev(returns) * Decimal(periods).sqrt()),
        "maximum_drawdown": str(drawdown),
    }
