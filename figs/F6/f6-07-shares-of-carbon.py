"""F6, Chapter 7, fig:krl-shares-of-carbon. The shares of carbon with bricks of 12, and an empty row for the free element."""

from _f6_07 import FULL, GREY, INK, SHARE, SOURCE, box, figure, math, page, say, wall


# page 15 of the print has marsh gas and others; here we take the column of page 9 and one line of page 15
ROWS = [(n, int(v)) for n, v in SHARE["carbon"]]
assert math.gcd(*[v for _, v in ROWS]) == 12


@figure("f6-07-shares-of-carbon", size=(FULL, 2.75), aspect="auto", kind="graph",
        alt="An empty dashed row: carbon, the free element, not known. Under it bars built from bricks of 12: " + ", ".join(f"{n} {v}" for n, v in sorted(ROWS, key=lambda r: r[1])) + ".")
def shares_of_carbon(c):
    page(c, FULL, 2.75)
    say(c, 4.4, 6.1, "carbon, the free element", pos="left", color=GREY)
    c.path([(4.6, 5.88), (9.8, 5.88), (9.8, 6.32), (4.6, 6.32)], closed=True, color=GREY, width=1.0, dash="dashed")
    say(c, 7.2, 6.1, "nobody has weighed it", color=GREY)
    for k, (name, v) in enumerate(sorted(ROWS, key=lambda r: r[1])):
        y = 6.1 - 0.64 * (k + 1)
        say(c, 4.4, y, name, pos="left", color=INK)
        end = wall(c, 4.6, y, 0.145, v, 12, "C")
        say(c, end + 0.2, y, str(v), pos="right", color=SOURCE)
    c.segment((4.6, 6.5), (4.6, 0.4), color=GREY, width=1.0)
    say(c, 4.6, 6.72, "carbon in one molecule, one brick = 12", pos="right", color=GREY)
    assert box
