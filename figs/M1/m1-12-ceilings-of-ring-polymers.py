"""M1, Chapter 12, fig:rop-ceilings. Ceilings at 1 mol/L of chains from rings with a double bond."""

from _m1_12 import FULL, GREY, HOT, W, figure, page, says, tint, words

ROWS = (("relatives of cyclopentene", 50, 100), ("cyclooctene with a ring of four", 0, 335), ("cyclooctene with a ring of five", 0, 614),
        ("ring of five with two O", 0, 646), ("with two O and one methyl group", 0, 675), ("with two O and two methyl groups", 0, 376))


@figure("m1-12-ceilings-of-ring-polymers", size=(FULL, 2.5), kind="graph",
        alt="Bars on a scale from 0 to 700 degrees Celsius. Relatives of cyclopentene from 50 to 100. Cyclooctene with a fused ring of four 335, with a fused ring of five 614, with a ring of five that has two oxygen atoms 646, the same with one methyl group 675, with two methyl groups 376.")
def f(c):
    page(c, FULL, 2.5)
    x0, x1, y0 = 5.6, W - 0.9, 1.1

    def x(t):
        return x0 + (x1 - x0) * t / 700
    for t in range(0, 701, 100):
        c.segment((x(t), y0), (x(t), 5.6), color="#D4D4D8", width=0.7)
        words(c, x(t), y0 - 0.28, str(t), GREY)
    words(c, (x0 + x1) / 2, 0.3, "ceiling at 1 mol/L, °C")
    for k, (name, a, b) in enumerate(ROWS):
        y = 5.2 - 0.72 * k
        c.polygon([(x(a), y - 0.21), (x(b), y - 0.21), (x(b), y + 0.21), (x(a), y + 0.21)], fill=tint(HOT, 0.5), color=HOT, width=1.0)
        words(c, x0 - 0.2, y, name, pos="left")
        words(c, x(b) + 0.13, y, f"{a} to {b}" if a else str(b), pos="right")
    says(c, W - 0.1, 5.97, "computed")
