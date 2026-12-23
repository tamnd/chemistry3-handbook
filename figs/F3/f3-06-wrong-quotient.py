"""F3, Chapter 6, fig:prp-wrong-quotient. The ratio of two volumes with a mark that is good to 1.15 percent."""

from math import sqrt

from _f3_06 import READ, SPREAD, block

from chb.figlib import FULL, figure

MARK = 2 / sqrt(3)
assert f"{MARK:.2f} {sqrt(2) * MARK:.2f}" == "1.15 1.63"
BARS = {"one jug": (("first volume", MARK, READ), ("second volume", MARK, READ), ("ratio", 0, SPREAD)),
        "two jugs": (("first volume", MARK, READ), ("second volume", MARK, READ), ("ratio", sqrt(2) * MARK, SPREAD))}


@figure("f3-06-wrong-quotient", size=(FULL * 0.9, 1.75), panels=2, cols=2, kind="graph",
        alt="Horizontal bars in percent. Both volumes have 1.15 percent on each side. With one jug the ratio has 0 percent. With two jugs it has 1.63 percent.")
def wrong_quotient(cs):
    for c, (words, rows) in zip(cs, BARS.items(), strict=True):
        for i, (name, v, colour) in enumerate(rows):
            y = -0.85 * i - (0.2 if i == 2 else 0)
            c.text((-0.2, y), name, pos="left", gap=0)
            if v:
                block(c, 0, y - 0.27, 2.0 * v, 0.54, colour)
            c.text((2.0 * v + 0.15, y), rf"{v:.2f}\%" if v else r"0\%", pos="right", gap=0, color=colour)
        c.segment((0, 0.45), (0, -2.35), width=0.9)
        c.segment((-2.7, -2.35), (4.9, -2.35), color="white", width=0.1)
        c.caption = words
