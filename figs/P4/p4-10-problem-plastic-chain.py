"""P4, Chapter 10, fig:whl-problem-plastic-chain. A starter opens, two chains of M grow, and two radicals join."""

from _p4_10 import FORWARD, FULL, HIDDEN, ball, page, way

from chb.figlib import figure

R, D = 0.27, 0.54


def chain(c, x, y, letters, end=None):
    """Balls in a row; end is the number of the ball with the single electron."""
    for i, s in enumerate(letters):
        ball(c, x + D * i, y, s, HIDDEN if s == "S" else FORWARD, R, dot=i == end)


@figure("p4-10-problem-plastic-chain", size=(FULL, 2.75), kind="mechanism",
        alt="Three rows. Start: the starter of two halves S opens into two radicals S. Turn: one half S with three balls M and a single electron "
            "takes up one more M, and the electron is at the new end. End: two chains with four balls each, end to end, join into one molecule.")
def plastic(c):
    page(c, FULL, 2.75)
    for y, name, k in ((6.0, "start", "k_\\mathrm{d}"), (3.7, "turn", "k_\\mathrm{p}"), (1.4, "end", "k_\\mathrm{e}")):
        c.text((0.2, y), name, pos="right", gap=0, color="muted")
        way(c, (6.3, y), (7.5, y), color="ink", width=1.3)
        c.label((6.9, y), k, pos="above", gap=3)
    chain(c, 3.2, 6.0, "SS")
    ball(c, 8.6, 6.0, "S", HIDDEN, R, dot=True)
    ball(c, 10.2, 6.0, "S", HIDDEN, R, dot=True)
    chain(c, 1.8, 3.7, "SMMM", 3)
    c.label((4.3, 3.7), "+", pos="center")
    ball(c, 5.0, 3.7, "M", FORWARD, R)
    chain(c, 8.2, 3.7, "SMMMM", 4)
    chain(c, 1.75, 1.85, "SMMM", 3)
    chain(c, 1.75, 0.95, "SMMM", 3)
    c.label((4.5, 1.4), "2\\ \\text{radicals}", pos="center", color=HIDDEN)
    chain(c, 8.2, 1.4, "SMMMMMMS")
