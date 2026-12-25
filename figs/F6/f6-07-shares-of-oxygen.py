"""F6, Chapter 7, fig:krl-shares-of-oxygen. All shares of oxygen on page 9, with bricks of 16; the one of ozone is left out."""

from _f6_07 import FULL, GREY, INK, SHARE, SOURCE, figure, math, page, say, wall


ROWS = [(n, int(v)) for n, v in SHARE["oxygen"] if n != "ozone"]
assert len(ROWS) == 10 and math.gcd(*[v for _, v in ROWS]) == 16


@figure("f6-07-shares-of-oxygen", size=(FULL, 2.85), aspect="auto", kind="graph",
        alt="Ten bars built from bricks of 16. The free gas has two bricks, 32. " + ", ".join(f"{n} {v}" for n, v in ROWS[1:]) + ".")
def shares_of_oxygen(c):
    page(c, FULL, 2.85)
    for k, (name, v) in enumerate(sorted(ROWS, key=lambda r: (r[0] != "oxygen", r[1]))):
        y = 6.45 - 0.62 * k
        say(c, 4.4, y, "oxygen, the free gas" if name == "oxygen" else name, pos="left", color=SOURCE if name == "oxygen" else INK)
        end = wall(c, 4.6, y, 0.135, v, 16, "O")
        say(c, end + 0.2, y, str(v), pos="right", color=SOURCE)
    c.segment((4.6, 6.9), (4.6, 0.55), color=GREY, width=1.0)
    say(c, 4.6, 7.05, "oxygen in one molecule, one brick = 16", pos="right", color=GREY)
