"""P6, Chapter 9, fig:lef-from-spectrum. The three parts of the entropy of steam, and the gap at the same scale."""

from _p6_09 import (
    FROM_HEATS,
    FROM_LIGHT,
    FULL,
    GAP,
    HEATS,
    LIGHT,
    MANY,
    PARTS,
    SMALL,
    grid,
    hatch,
    page,
    rect,
    words,
)
from chb.figlib import figure


@figure("p6-09-steam-from-its-spectrum", size=(FULL, 1.95), kind="graph",
        alt="Two bars on one scale from 0 joules per kelvin and mole. Upper bar, from the spectrum: flying 144.91, turning 43.77, "
            "shaking 0.03, together 188.71. Lower bar, from the heats: 185.44, and a small hatched field of 3.27 at its end.")
def f(c):
    page(c, FULL, 1.95)
    x0, k = 0.5, 0.0625
    grid(c, [x0 + k * v for v in (0, 50, 100, 150)], 0.95, 4.0)
    for v in (0, 50, 100, 150):
        words(c, x0 + k * v, 0.65, str(v), size=SMALL)
    words(c, x0 + 75 * k, 0.2, "entropy in J/(K mol)", size=SMALL)
    x = x0
    for v, s, deep in zip(PARTS[:2], ("flying", "turning"), (0.72, 0.45)):
        rect(c, x, 3.0, x + k * v, 3.75, color=LIGHT, fill=LIGHT, k=deep, width=0.8)
        words(c, x + k * v / 2, 3.375, f"{s} {v:.2f}")
        x += k * v
    words(c, x + 0.1, 4.3, "shaking 0.03: thinner than this line", pos="left", size=SMALL, color=LIGHT)
    c.segment((x, 4.12), (x, 3.78), color=LIGHT, width=0.8, arrow="->")
    words(c, x0 + k * FROM_LIGHT + 0.12, 3.375, f"{FROM_LIGHT:.2f}", pos="right", color=LIGHT)
    e = x0 + k * FROM_HEATS
    rect(c, x0, 1.4, e, 2.15, color=HEATS, fill=HEATS, k=0.78, width=0.8)
    words(c, (x0 + e) / 2, 1.775, f"the account from the heats: {FROM_HEATS:.2f}")
    rect(c, e, 1.4, x0 + k * FROM_LIGHT, 2.15, color=MANY, fill=MANY, k=0.5, width=0.8)
    hatch(c, e, 1.4, x0 + k * FROM_LIGHT, 2.15, step=0.1)
    words(c, x0 + k * FROM_LIGHT + 0.12, 1.775, f"gap {GAP:.2f}", pos="right", color=MANY)
