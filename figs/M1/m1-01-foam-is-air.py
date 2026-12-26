"""M1, Chapter 1, fig:btl-foam-is-air. A clear cup and a foam cup of polystyrene, with the share of plastic in each."""

from _m1_01 import TWO, cup, page, tint, words

from chb.figlib import FULL, figure
from chb.figlib.tikz import FILL


@figure("m1-01-foam-is-air", size=(FULL, 1.75), kind="graph",
        alt="Left a clear cup with a full bar: 100 percent plastic. Right a foam cup with a bar that is almost empty: 1 to 3 percent plastic, and the rest is air.")
def foam(c):
    page(c, FULL, 1.75)
    for x, kind in ((1.9, False), (8.0, True)):
        cup(c, x, 1.0, 1.75, foam=kind)
        words(c, x, 0.45, "foam cup" if kind else "clear cup")
        a, b = x + 2.0, x + 2.75
        c.polygon([(a, 1.0), (b, 1.0), (b, 3.9), (a, 3.9)], fill="white", color="ink", width=0.9, layer=FILL)
        for share, k in (((0.03, 0.5), (0.01, 0.0)) if kind else ((1.0, 0.35),)):
            c.polygon([(a, 1.0), (b, 1.0), (b, 1.0 + 2.9 * share), (a, 1.0 + 2.9 * share)], fill=tint(TWO, k), color=None)
        words(c, b + 0.2, 1.1 if kind else 2.45, r"1 to 3\,\% plastic" if kind else r"100\,\% plastic", TWO, pos="right")
        if kind:
            words(c, b + 0.2, 2.45, "air", pos="right")
