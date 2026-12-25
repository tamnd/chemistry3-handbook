"""P6, Chapter 9, fig:lef-summary. Two accounts, a gap, two rules, two counts."""

from _p6_09 import (
    FROM_HEATS,
    FROM_LIGHT,
    FULL,
    GAP,
    GREY,
    HEATS,
    LIGHT,
    MANY,
    SMALL,
    STORE,
    WAY,
    arrow,
    card,
    draw_sheet,
    hatch,
    page,
    random_sheet,
    rect,
    words,
)
from chb.figlib import figure


@figure("p6-09-summary-order-and-memory", size=(FULL, 2.75), kind="drawing",
        alt="From left to right. Two cards, heats 185.4 and spectrum 188.7. An arrow to a hatched field, the gap 3.3. In the middle a sheet "
            "of ice with arrows, two rules. An arrow to two cards: the short count gives 1.5 ways for each molecule, or 3.37, and the full "
            "count of a flat sheet goes down to 1.54. An arrow leads from the count back to the gap: the same number.")
def f(c):
    page(c, FULL, 2.75)
    for x, s in ((1.6, "two accounts"), (5.75, "two rules"), (10.9, "two counts")):
        words(c, x, 6.55, s, color=STORE)
    c.segment((0.2, 6.2), (13.2, 6.2), color=STORE, width=0.8)
    card(c, 0.3, 4.75, 2.9, 5.8, ["heats", f"{FROM_HEATS:.1f}"], color=HEATS)
    card(c, 0.3, 3.3, 2.9, 4.35, ["spectrum", f"{FROM_LIGHT:.1f}"], color=LIGHT)
    draw_sheet(c, 4.4, 5.3, *random_sheet(3, 3, 5), 1.15, stub=0.55, color=WAY, width=1.2, pale=False)
    words(c, 5.72, 1.95, "one on each line,", size=SMALL, color=WAY)
    words(c, 5.72, 1.55, "two near each oxygen", size=SMALL, color=WAY)
    card(c, 8.7, 4.6, 13.1, 5.8, ["short: $4\\times\\frac38 = 1.5$ ways", "for each molecule"], color=MANY)
    card(c, 8.7, 3.0, 13.1, 4.2, ["full, on a flat sheet:", "from 2.06 down to 1.54"], color=MANY)
    arrow(c, (7.85, 4.2), (8.55, 4.2), color=STORE, width=1.6)
    rect(c, 0.3, 0.45, 2.9, 1.65, color=MANY, fill="white", k=0.0, width=1.0)
    hatch(c, 0.3, 0.45, 2.9, 1.65, step=0.32, width=0.25)
    words(c, 1.6, 1.05, f"gap {GAP:.1f}", color=MANY)
    arrow(c, (1.6, 3.1), (1.6, 1.85), color=STORE, width=1.6)
    card(c, 8.7, 0.45, 13.1, 1.65, r"$R\ln 1.5 = 3.37$ J/(K mol)", color=MANY)
    arrow(c, (10.9, 2.8), (10.9, 1.85), color=STORE, width=1.6)
    c.segment((3.2, 0.95), (8.4, 0.95), color=MANY, width=1.8, arrow="<->")
    words(c, 5.8, 0.5, "the same number", color=GREY)
