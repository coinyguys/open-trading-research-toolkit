# Open Trading Research Toolkit (`otrt`)

A lightweight, dependency-free Python toolkit for options strategy research and backtesting data quality checks.

## Features
- **OHLCV Bar Validation (`otrt.validation`)**: Detect missing fields, negative prices/volume, high/low inconsistencies, and non-monotonic timestamps.
- **Option Symbol Normalization (`otrt.options`)**: Parse and normalize common option contract symbol formats into canonical `UNDERLYING-EXPIRY-STRIKE-CE|PE` form.
- **Transaction Cost Modeling (`otrt.costs`)**: Estimate flat brokerage, exchange fee, and slippage (bps) per trade leg.
- **Performance Metrics (`otrt.metrics`)**: Compute total return, mean return, annualized volatility, Sharpe ratio, max drawdown, and win rate.

## Installation
```bash
pip install -e ".[dev]"
```

## Quick Start
```python
from otrt import (
    validate_ohlcv_bars,
    normalize_option_symbol,
    estimate_trade_cost,
    compute_performance_metrics,
)

issues = validate_ohlcv_bars([
    {"timestamp": "2026-01-01T09:15:00", "open": 100, "high": 105, "low": 99, "close": 102, "volume": 1000},
])
print("Validation issues:", issues)
print("Normalized symbol:", normalize_option_symbol("nifty 29jan26 24500 p"))
print("Cost estimate:", estimate_trade_cost(100.0, 50))
print("Metrics:", compute_performance_metrics([0.02, -0.01, 0.03, -0.02]))
```

## Running Tests
```bash
pytest
```

## License
MIT License — see [LICENSE](LICENSE).
