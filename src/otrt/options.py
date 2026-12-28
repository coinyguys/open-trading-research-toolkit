"""Option contract parsing and normalization utilities."""

import re
from dataclasses import dataclass
from typing import Optional


@dataclass(frozen=True)
class OptionContract:
    underlying: str
    expiry: str
    strike: float
    option_type: str  # "CE" or "PE"


_PATTERN = re.compile(
    r"^(?P<underlying>[A-Z]+)[-_ ]?(?P<expiry>\d{4}-\d{2}-\d{2}|\d{8}|\d{2}[A-Z]{3}\d{2,4})[-_ ]?(?P<strike>\d+(?:\.\d+)?)[-_ ]?(?P<opt>CE|PE|C|P)$",
    re.IGNORECASE,
)


def parse_option_contract(symbol: str) -> Optional[OptionContract]:
    """Parse common option symbol formats into a normalized OptionContract."""
    cleaned = symbol.strip().upper()
    match = _PATTERN.match(cleaned)
    if not match:
        return None
    opt = match.group("opt").upper()
    if opt == "C":
        opt = "CE"
    elif opt == "P":
        opt = "PE"
    return OptionContract(
        underlying=match.group("underlying").upper(),
        expiry=match.group("expiry").upper(),
        strike=float(match.group("strike")),
        option_type=opt,
    )


def normalize_option_symbol(symbol: str) -> str:
    """Return canonical ``UNDERLYING-EXPIRY-STRIKE-CE|PE`` format."""
    contract = parse_option_contract(symbol)
    if contract is None:
        raise ValueError(f"Unrecognized option symbol format: {symbol!r}")
    strike_str = (
        str(int(contract.strike))
        if contract.strike.is_integer()
        else f"{contract.strike:g}"
    )
    return f"{contract.underlying}-{contract.expiry}-{strike_str}-{contract.option_type}"
