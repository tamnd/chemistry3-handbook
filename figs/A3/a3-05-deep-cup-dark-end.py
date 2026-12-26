"""A3, Chapter 5, fig:glw-deep-cup. Two cells seen from above, with 1 mg/L and with 65 mg/L of quinine."""

from _a3_05 import FULL, GLOW, IN, RIGHT, absorbance, cell, lamp, page, rect, words

from chb.figlib import figure


@figure("a3-05-deep-cup-dark-end", size=(FULL, 3.0), kind="drawing",
        alt="Two square cells seen from above, each with a lamp on the left and a detector that looks at the middle fifth "
            "from one side. In the cell with 1 milligram in a litre the glow is faint and even from wall to wall. In the cell "
            "with 65 milligrams it is strong at the left wall, weaker in the middle and nearly gone at the right wall.")
def fig(c):
    page(c, FULL, 3.0)
    for x0, mg, left in ((0.3, 1, "98"), (7.1, 65, "29")):
        a = absorbance(mg)
        assert f"{100 * 10 ** (-a / 2):.0f}" == left
        lamp(c, x0 + 0.75, 2.8, 0.34)
        for y in (1.9, 2.8, 3.7):
            c.arrow((x0 + 1.45, y), (x0 + 2.25, y), color=IN, width=1.2)
        x, s = x0 + 2.4, 2.9
        cell(c, x, 1.35, s, a, strong=0.95 if mg > 1 else 0.6)
        u, v = x + 0.4 * s, x + 0.6 * s
        for z in (u, v):
            c.segment((z, 1.35), (z, 5.05), color=RIGHT, width=1.0, dash="dashed")
        rect(c, x + 0.5 * s - 1.05, 5.1, x + 0.5 * s + 1.05, 5.75, color=RIGHT, fill=RIGHT, k=0.86, width=1.3)
        words(c, x + 0.5 * s, 5.43, "detector", color=RIGHT)
        words(c, x + 0.5 * s, 0.85, f"{mg} mg/L", color=GLOW)
        words(c, x + 0.5 * s, 0.38, f"light left in the middle: {left} \\%", color="mutedtext")
    words(c, 0.3, 6.9, "seen from above; the light comes from the left", pos="right", color="mutedtext")
