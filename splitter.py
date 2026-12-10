"""Split a restaurant bill between friends, tip included (practice project)."""
from decimal import Decimal, ROUND_UP


def per_person(total, people, tip_pct=15):
    """Each person's share, rounded UP to the cent so the bill is always covered."""
    if people < 1:
        raise ValueError("people must be at least 1")
    if tip_pct < 0:
        raise ValueError("tip cannot be negative")
    bill = Decimal(str(total))
    with_tip = bill * (1 + Decimal(str(tip_pct)) / 100)
    return (with_tip / people).quantize(Decimal("0.01"), rounding=ROUND_UP)
