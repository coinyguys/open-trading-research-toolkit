"""OHLCV historical bar validation utilities."""

from dataclasses import dataclass
from typing import Iterable, List, Mapping, Any


@dataclass(frozen=True)
class ValidationIssue:
    index: int
    timestamp: str
    field: str
    message: str


def validate_ohlcv_bars(bars: Iterable[Mapping[str, Any]]) -> List[ValidationIssue]:
    """Validate a sequence of OHLCV bar dicts.

    Expected keys: ``timestamp``, ``open``, ``high``, ``low``, ``close``, ``volume``.
    Checks for missing keys, negative prices/volume, high/low consistency,
    and non-increasing timestamps.
    """
    issues: List[ValidationIssue] = []
    required = ("timestamp", "open", "high", "low", "close", "volume")
    prev_ts: str | None = None

    for idx, bar in enumerate(bars):
        ts = str(bar.get("timestamp", ""))
        missing = [k for k in required if k not in bar or bar[k] is None]
        if missing:
            issues.append(
                ValidationIssue(
                    index=idx,
                    timestamp=ts,
                    field=",".join(missing),
                    message=f"Missing required field(s): {', '.join(missing)}",
                )
            )
            continue

        o, h, l, c, v = (
            float(bar["open"]),
            float(bar["high"]),
            float(bar["low"]),
            float(bar["close"]),
            float(bar["volume"]),
        )

        if any(p <= 0 for p in (o, h, l, c)):
            issues.append(
                ValidationIssue(idx, ts, "price", "OHLC prices must be positive")
            )
        if v < 0:
            issues.append(
                ValidationIssue(idx, ts, "volume", "Volume cannot be negative")
            )
        if h < max(o, c, l):
            issues.append(
                ValidationIssue(idx, ts, "high", "High is lower than open/close/low")
            )
        if l > min(o, c, h):
            issues.append(
                ValidationIssue(idx, ts, "low", "Low is higher than open/close/high")
            )
        if prev_ts is not None and ts <= prev_ts:
            issues.append(
                ValidationIssue(
                    idx, ts, "timestamp", "Timestamp is not strictly increasing"
                )
            )
        prev_ts = ts

    return issues
