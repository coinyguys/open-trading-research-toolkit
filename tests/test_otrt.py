import unittest

from otrt import (
    CostModel,
    compute_performance_metrics,
    estimate_trade_cost,
    normalize_option_symbol,
    parse_option_contract,
    validate_ohlcv_bars,
)


class TestOTRT(unittest.TestCase):
    def test_validate_ohlcv_bars_clean(self):
        bars = [
            {"timestamp": "2026-01-01T09:15:00", "open": 100, "high": 105, "low": 99, "close": 102, "volume": 1000},
            {"timestamp": "2026-01-01T09:16:00", "open": 102, "high": 106, "low": 101, "close": 104, "volume": 1200},
        ]
        self.assertEqual(validate_ohlcv_bars(bars), [])

    def test_validate_ohlcv_bars_catches_issues(self):
        bars = [
            {"timestamp": "2026-01-01T09:16:00", "open": 100, "high": 95, "low": 99, "close": 102, "volume": -5},
            {"timestamp": "2026-01-01T09:15:00", "open": -1, "high": 10, "low": 1, "close": 5, "volume": 10},
            {"timestamp": "2026-01-01T09:17:00", "open": 100},
        ]
        issues = validate_ohlcv_bars(bars)
        self.assertGreaterEqual(len(issues), 4)
        fields = {i.field for i in issues}
        self.assertIn("high", fields)
        self.assertIn("volume", fields)
        self.assertIn("timestamp", fields)
        self.assertIn("price", fields)

    def test_parse_and_normalize_option_symbol(self):
        contract = parse_option_contract("NIFTY-2026-01-29-24500-C")
        self.assertIsNotNone(contract)
        self.assertEqual(contract.underlying, "NIFTY")
        self.assertEqual(contract.expiry, "2026-01-29")
        self.assertEqual(contract.strike, 24500.0)
        self.assertEqual(contract.option_type, "CE")
        self.assertEqual(normalize_option_symbol("nifty 29jan26 24500 p"), "NIFTY-29JAN26-24500-PE")

    def test_normalize_invalid_symbol(self):
        with self.assertRaises(ValueError):
            normalize_option_symbol("INVALID")

    def test_estimate_trade_cost(self):
        res = estimate_trade_cost(100.0, 50, CostModel(brokerage_flat=20.0, exchange_pct=0.0005, slippage_bps=2.0))
        self.assertEqual(res["turnover"], 5000.0)
        self.assertEqual(res["brokerage"], 20.0)
        self.assertEqual(res["exchange_fee"], 2.5)
        self.assertEqual(res["slippage"], 1.0)
        self.assertEqual(res["total_cost"], 23.5)

    def test_estimate_trade_cost_negative_raises(self):
        with self.assertRaises(ValueError):
            estimate_trade_cost(-1.0, 10)

    def test_compute_performance_metrics(self):
        returns = [0.02, -0.01, 0.03, 0.0, -0.02]
        m = compute_performance_metrics(returns)
        self.assertEqual(m["count"], 5.0)
        self.assertEqual(m["win_rate"], 0.4)
        self.assertGreater(m["max_drawdown"], 0)
        self.assertGreater(m["volatility"], 0)

    def test_compute_performance_metrics_empty(self):
        m = compute_performance_metrics([])
        self.assertEqual(m["count"], 0)
        self.assertEqual(m["sharpe"], 0.0)


if __name__ == "__main__":
    unittest.main()
