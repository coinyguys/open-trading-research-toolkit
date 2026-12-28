"""Brokerage, statutory fee, and slippage cost modeling."""

from dataclasses import dataclass


@dataclass(frozen=True)
class CostModel:
    """Simple per-trade transaction cost model."""

    brokerage_flat: float = 20.0
    exchange_pct: float = 0.0005  # 0.05% of turnover
    slippage_bps: float = 2.0  # 2 basis points per leg


def estimate_trade_cost(
    price: float,
    quantity: int,
    model: CostModel | None = None,
) -> dict[str, float]:
    """Estimate total cost components for a single trade leg."""
    if price < 0 or quantity < 0:
        raise ValueError("price and quantity must be non-negative")
    cfg = model or CostModel()
    turnover = price * quantity
    brokerage = cfg.brokerage_flat if turnover > 0 else 0.0
    exchange_fee = turnover * cfg.exchange_pct
    slippage = turnover * (cfg.slippage_bps / 10_000.0)
    total = brokerage + exchange_fee + slippage
    return {
        "turnover": round(turnover, 4),
        "brokerage": round(brokerage, 4),
        "exchange_fee": round(exchange_fee, 4),
        "slippage": round(slippage, 4),
        "total_cost": round(total, 4),
    }
