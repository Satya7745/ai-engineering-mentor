"""Offline checkout policy lab. Python 3.9+, synthetic data, no payments."""
from dataclasses import dataclass, replace


@dataclass(frozen=True)
class Quote:
    sku: str
    total_inr: int
    seller: str
    stock: int = 1


def decide(approved, current, limit, status):
    """Model one order. The caller supplies trusted order state and approval."""
    if status == "paid":
        return "RETURN_RECEIPT"
    if status != "unpaid":
        return "RECONCILE"
    if current is None or current.stock < 1 or current.total_inr <= 0:
        return "STOP"
    if current.total_inr > limit:
        return "OVER_BUDGET"
    if approved is None or (approved.sku, approved.total_inr, approved.seller) != (
        current.sku, current.total_inr, current.seller
    ):
        return "ASK_AGAIN"
    return "READY"


q = Quote("BAG-BLUE", 2400, "A")
cases = [
    ("unchanged", q, q, "unpaid", "READY"),
    ("no approval", None, q, "unpaid", "ASK_AGAIN"),
    ("price up", q, replace(q, total_inr=2499), "unpaid", "ASK_AGAIN"),
    ("price down", q, replace(q, total_inr=2299), "unpaid", "ASK_AGAIN"),
    ("over cap", q, replace(q, total_inr=2501), "unpaid", "OVER_BUDGET"),
    ("seller swap", q, replace(q, seller="B"), "unpaid", "ASK_AGAIN"),
    ("item swap", q, replace(q, sku="BAG-RED"), "unpaid", "ASK_AGAIN"),
    ("sold out", q, replace(q, stock=0), "unpaid", "STOP"),
    ("missing quote", q, None, "unpaid", "STOP"),
    ("timeout", q, q, "unknown", "RECONCILE"),
    ("duplicate", q, q, "paid", "RETURN_RECEIPT"),
]


if __name__ == "__main__":
    failures = 0
    for name, approved, current, status, expected in cases:
        actual = decide(approved, current, 2500, status)
        failures += actual != expected
        print(f"{name:15} {actual:16} expected {expected}")
    print(f"{len(cases) - failures}/{len(cases)} passed")
    raise SystemExit(int(failures > 0))
