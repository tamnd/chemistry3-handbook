"""A3, Chapter 10: drop becomes a cloud."""

from _a3_10 import ANALYTE, lines, page, tint
from chb.figlib import FULL, figure


@figure("a3-10-drop-becomes-a-cloud", size=(FULL, 2.3), aspect="auto", kind="drawing",
        alt="A tiny blue drop beside a large pale ball. The large ball has eleven times the width of the drop.")
def drop_becomes_a_cloud(c):
    page(c, FULL, 2.3)
    c.circle((9.6, 3.0), 2.5, fill=tint(ANALYTE, 0.92), color=ANALYTE, width=0.9, dash="dashed")
    c.circle((2.6, 3.0), 2.5 / 1358 ** (1 / 3), fill=tint(ANALYTE, 0.3), color=ANALYTE, width=0.9)
    lines(c, 2.6, 2.2, ["liquid water", "0.2 mL"])
    lines(c, 9.6, 3.2, ["the same water as vapour", "272 mL"])
    c.arrow((3.9, 3.0), (6.6, 3.0), width=1.2)
