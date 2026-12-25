"""P7, Chapter 8, fig:wal-check-how-many. Three cells of different size for question 1."""

from _p7 import STRUT, WATER, page, tint
from _p7_08 import F

from chb.figlib import FULL, figure


def part(radius):
    """Equation (part = 3 C U / F c r) with 0.01 F/m^2, 90 mV and 100 mol/m^3."""
    return 3 * 0.01 * 0.090 / (F * 100 * radius)


assert [f"{part(r):.1e}" for r in (1e-6, 1e-5, 1e-4)] == ["2.8e-04", "2.8e-05", "2.8e-06"]


@figure("p7-08-check-how-many", size=(FULL, 2.2), kind="drawing",
        alt="Three round cells, a small one, a middle one and a large one, with the radii 1, 10 and 100 micrometres. Under the middle one stands: 2.8 of 100,000 "
            "ions leave. Under the other two the place for the number is empty.")
def how_many(c):
    page(c, FULL, 2.2)
    rows = ((2.2, 0.35, "1 µm", ""), (6.7, 0.75, "10 µm", "2.8 of 100,000"), (11.2, 1.3, "100 µm", ""))
    for x, r, size, words in rows:
        c.circle((x, 3.95), r, color="ink", width=1.1, fill=tint(WATER, 0.85))
        c.text((x, 2.2), STRUT + "radius " + size)
        c.rounded_rect(x - 1.55, 0.95, x + 1.55, 1.65, 0.1, color="muted", width=0.8, fill="white")
        if words:
            c.text((x, 1.3), STRUT + words)
        c.text((x, 0.5), STRUT + "part that leaves", color="mutedtext")
