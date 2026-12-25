"""P6, Chapter 9, fig:lef-gap-meets-count. The gap, the measurement of 1974 and counts with w ways for each molecule."""

from _p6_09 import (
    FULL,
    GAP,
    HEATS,
    MANY,
    MARK,
    MEASURED,
    SMALL,
    STORE,
    R,
    grid,
    log,
    page,
    rect,
    tint,
    words,
)
from chb.figlib import figure

COUNTS = ((1.0, "$w=1$"), (1.25, "$w=1.25$"), (1.5, "$w=1.5$"), (1.75, "$w=1.75$"), (2.0, "$w=2$"))
assert [f"{R * log(w):.2f}" for w, _ in COUNTS] == ["0.00", "1.86", "3.37", "4.65", "5.76"]


@figure("p6-09-gap-meets-count", size=(FULL, 2.1), kind="graph",
        alt="A scale from 0 to 6 joules per kelvin and mole. Top: a dot at 3.27, the gap of the two accounts. Middle: a dot at 3.4 with a "
            "bar from 3.2 to 3.6, measured in 1974. Bottom: rings for counts, w = 1 at 0, 1.25 at 1.86, 1.5 at 3.37, 1.75 at 4.65 and "
            "2 at 5.76. Only the ring for 1.5 lies under the dots.")
def f(c):
    page(c, FULL, 2.1)
    x0, k = 4.3, 1.42
    grid(c, [x0 + k * v for v in range(7)], 0.95, 5.0)
    for v in range(7):
        words(c, x0 + k * v, 0.65, str(v), size=SMALL)
    words(c, x0 + 3 * k, 0.2, "leftover entropy in J/(K mol)", size=SMALL)
    rect(c, x0 + 3.2 * k, 0.95, x0 + 3.6 * k, 5.0, color=None, fill=STORE, k=0.85)
    for y, s in ((4.4, "the gap of our accounts"), (3.2, "measured, 1974"), (1.75, "counted: $R\\ln w$")):
        words(c, 0.2, y, s, pos="right", color=MANY if y < 2 else HEATS if y > 4 else "ink")
    p = x0 + k * GAP
    c.circle((p, 4.4), 0.11, color=HEATS, fill=HEATS, width=0.5, layer=MARK)
    words(c, p - 0.35, 4.4, f"{GAP:.2f}", pos="left", color=HEATS)
    c.segment((x0 + 3.2 * k, 3.2), (x0 + 3.6 * k, 3.2), color=MEASURED, width=1.4)
    for v in (3.2, 3.6):
        c.segment((x0 + k * v, 3.05), (x0 + k * v, 3.35), color=MEASURED, width=1.2)
    c.circle((x0 + k * 3.4, 3.2), 0.11, color=MEASURED, fill=MEASURED, width=0.5, layer=MARK)
    words(c, x0 + 3.2 * k - 0.2, 3.2, r"$3.4\pm0.2$", pos="left")
    for w, s in COUNTS:
        x = x0 + k * R * log(w)
        c.circle((x, 1.75), 0.13, color=MANY, fill=tint(MANY, 0.4) if w == 1.5 else "white", width=1.4, layer=MARK)
        words(c, x, 2.2, s, color=MANY, size=SMALL)
        words(c, x, 1.3, f"{R * log(w):.2f}", color=MANY, size=SMALL)
