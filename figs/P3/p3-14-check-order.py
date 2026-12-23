"""P3, Chapter 14, fig:cou-check-order. Three invented metals for a question."""

from _p3_14 import FULL, figure, page, pl

W, H = 0.8 * FULL, 2.8
BOIL = 1000


def x_line(t):
    return -300 + 0.18 * t


def y_line(t):
    return -560 + 0.20 * t


def z_line(t):
    return -630 + 0.20 * t if t < BOIL else -430 + 0.4333 * (t - BOIL)


assert abs(y_line(1300) - z_line(1300)) < 0.1


@figure("p3-14-check-order", size=(W, H), kind="graph",
        alt="A graph of the Gibbs energy for 1 mole of oxygen from 300 to 1500 K with three lines. X is the highest and Y lies lower. Z is the lowest up to 1000 K, bends up there and crosses Y at 1300 K.")
def check(c):
    page(c, W, H)
    f = pl.Frame(c, (300, 1500), (-600, 0), box=(1.6, 0.95, 9.3, 6.2))
    f.axes("T", r"\Delta G^\circ", "K", "kJ/mol", xticks=range(300, 1501, 200), yticks=range(-600, 1, 100), over=0.25)
    for fn, colour, letter, knots in ((x_line, "#B45309", "X", (300, 1500)), (y_line, "#0F6868", "Y", (300, 1500)), (z_line, "#1D4ED8", "Z", (300, BOIL, 1500))):
        c.path([tuple(f(t, fn(t))) for t in knots], color=colour, width=2.0)
        c.text(f(320, fn(320)) + (0.1, 0.1), letter, pos="above right" if letter != "Z" else "below right", color=colour, gap=2)
