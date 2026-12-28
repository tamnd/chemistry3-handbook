"""T2, Chapter 9, fig:dst-summary-distillation. The chapter in four pictures."""

import csv

from _t2_09 import (
    FEED,
    FULL,
    GREY,
    LOWER,
    MOLECULES,
    OUR,
    ROOT,
    UPPER,
    WRONG,
    Column,
    dot,
    feeds,
    foot,
    frame,
    head,
    least,
    minimum_stages,
    page,
    rect,
    stairs,
    tower,
    vapour,
    words,
)

from chb.figlib import figure

with (ROOT / "data/T2/ethanol-water-2026/extract/at-101-kpa.csv").open(encoding="utf-8") as f:
    WALL = sorted({(0.0, 0.0), (1.0, 1.0), *((float(r["x1"]), float(r["y1"])) for r in csv.DictReader(f))})


def small(c, x, y, s, line=None):
    """A bare square with the diagonal and a curve."""
    g = lambda a, b: (x + s * a, y + s * b)                                                        # noqa: E731
    rect(c, x, y, x + s, y + s, colour=GREY, width=0.9)
    c.segment(g(0, 0), g(1, 1), color=GREY, width=0.8)
    c.path([g(*p) for p in (line or [(i / 60, vapour(i / 60)) for i in range(61)])], color=MOLECULES, width=1.5)
    return g


@figure("t2-09-summary-distillation", size=(FULL, 3.6), kind="drawing",
        alt="Four pictures. A tower with a feed in the middle, an upper and a lower part, a condenser and a boiler. The square with two lines and "
            "steps. Two small squares, one with steps down to the diagonal and one where the lines touch the curve. The square of ethanol and water, "
            "where the curve meets the diagonal at 0.90.")
def views(c):
    page(c, FULL, 3.6)
    c.segment((6.73, 0.4), (6.73, 8.7), color="#E5E7EB", width=0.8)
    c.segment((0.3, 4.55), (13.1, 4.55), color="#E5E7EB", width=0.8)
    x, y, w, h = 1.6, 5.75, 0.75, 1.9
    v = tower(c, x, y, w, h, 6, vapours=False, drop=False, chan=0.11, lip=0.11)
    head(c, x, y, w, h, out=1.1, high=0.3, name="", box=(0.75, 0.32), heat=False, down=0.05)
    foot(c, x, y, w, out=1.1, name="", box=(0.75, 0.32), heat=False, low=0.12, up=0.2)
    feeds(c, x, v[3] + 0.15, 0.8, width=1.5)
    words(c, x - 0.45, v[3] + 0.45, "feed", colour=FEED)
    words(c, 4.0, 7.05, "washes B out", pos="right", colour=UPPER)
    words(c, 4.0, 6.35, "boils A out", pos="right", colour=LOWER)
    words(c, 3.5, 4.9, "two parts")
    g = small(c, 8.4, 5.35, 3.2)
    frame(c, g, OUR, width=1.3)
    stairs(c, g, OUR, width=0.9)
    words(c, 10.0, 4.95, f"the steps: {OUR.n:.1f} stages")
    whole, few = Column(1e9), minimum_stages()
    r, xp, yp = least()
    assert round(few, 1) == 6.4 and round(r, 2) == 1.10
    g = small(c, 0.5, 1.35, 2.7)
    stairs(c, g, whole, width=0.9)
    words(c, 1.85, 0.75, ["fewest stages,", "6.4"])
    g = small(c, 3.7, 1.35, 2.7)
    c.path([g(OUR.xd, OUR.xd), g(xp, yp)], color=UPPER, width=1.3)
    c.path([g(OUR.xb, OUR.xb), g(xp, yp)], color=LOWER, width=1.3)
    dot(c, g(xp, yp), r=0.07)
    words(c, 5.05, 0.75, ["least reflux,", "1.10"])
    g = small(c, 8.4, 1.1, 3.2, WALL)
    dot(c, g(0.9, 0.9), WRONG, r=0.09)
    c.path([g(0.9, 0), g(0.9, 1)], color=WRONG, width=1.1, dash="dashed")
    words(c, 10.0, 0.65, "the wall at $\\alpha = 1$")
