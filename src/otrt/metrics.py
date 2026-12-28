"""Performance metrics for trade PnL and return series."""

import math
from typing import Sequence


def compute_performance_metrics(
    returns: Sequence[float],
    risk_free_rate: float = 0.0,
    periods_per_year: int = 252,
) -> dict[str, float]:
    """Compute summary performance metrics from periodic returns (e.g., daily).

    Args:
        returns: Sequence of periodic simple returns (e.g., 0.01 for +1%).
        risk_free_rate: Annualized risk-free rate (default 0.0).
        periods_per_year: Number of periods per year (default 252 trading days).
    """
    n = len(returns)
    if n == 0:
        return {
            "count": 0,
            "total_return": 0.0,
            "mean_return": 0.0,
            "volatility": 0.0,
            "sharpe": 0.0,
            "max_drawdown": 0.0,
            "win_rate": 0.0,
        }

    equity = 1.0
    peak = 1.0
    max_dd = 0.0
    wins = 0
    for r in returns:
        equity *= 1.0 + r
        if equity > peak:
            peak = equity
        dd = (peak - equity) / peak if peak > 0 else 0.0
        if dd > max_dd:
            max_dd = dd
        if r > 0:
            wins += 1

    mean_r = sum(returns) / n
    if n > 1:
        var = sum((r - mean_r) ** 2 for r in returns) / (n - 1)
        std = math.sqrt(var)
    else:
        std = 0.0

    rf_per_period = risk_free_rate / periods_per_year
    sharpe = (
        ((mean_r - rf_per_period) / std) * math.sqrt(periods_per_year)
        if std > 0
        else 0.0
    )

    return {
        "count": float(n),
        "total_return": round(equity - 1.0, 6),
        "mean_return": round(mean_r, 6),
        "volatility": round(std * math.sqrt(periods_per_year), 6),
        "sharpe": round(sharpe, 4),
        "max_drawdown": round(max_dd, 6),
        "win_rate": round(wins / n, 4),
    }
