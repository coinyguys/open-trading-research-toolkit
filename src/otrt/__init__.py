"""Open Trading Research Toolkit."""

from .validation import ValidationIssue, validate_ohlcv_bars
from .options import normalize_option_symbol, parse_option_contract
from .costs import CostModel, estimate_trade_cost
from .metrics import compute_performance_metrics

__all__ = [
    "ValidationIssue",
    "validate_ohlcv_bars",
    "normalize_option_symbol",
    "parse_option_contract",
    "CostModel",
    "estimate_trade_cost",
    "compute_performance_metrics",
]

__version__ = "0.1.0"
