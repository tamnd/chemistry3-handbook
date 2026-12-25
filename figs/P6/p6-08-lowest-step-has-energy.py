"""P6, Chapter 8, fig:qui-lowest-step. The valley of a spring with its levels, half a step above the bottom."""

from _p6_08 import ENERGY, FACTOR, FULL, GREY, SMALL, WAY, arrow, exp, page, sqrt, tint, words

from chb.figlib import figure


@figure("p6-08-lowest-step-has-energy", size=(FULL, 3.1), kind="energy-profile",
        alt="A valley with four levels at a half, three halves, five halves and seven halves of a step above its bottom. On the lowest level "
        "lies a hill of light colour that is highest in the middle and reaches a little beyond the walls of the valley.")
def f(c):
    page(c, FULL, 3.1)
    x0, y0, k, s = 5.4, 1.15, 1.5, 1.05  # the middle, the bottom, one step, one unit of length

    def wall(u):
        return y0 + k * u * u / 2

    n = 120
    c.path([(x0 + s * u, wall(u)) for u in (-2.85 + 5.7 * i / n for i in range(n + 1))], width=1.8)
    for v in range(4):
        e = v + 0.5
        u = sqrt(2 * e)
        c.segment((x0 - s * u, y0 + k * e), (x0 + s * u, y0 + k * e), color=WAY if v == 0 else GREY, width=2.2 if v == 0 else 1.2)
        words(
            c,
            x0 + s * 3.0,
            y0 + k * e,
            ("$\\frac12$", "$\\frac32$", "$\\frac52$", "$\\frac72$")[v] + " $h\\nu$",
            pos="right",
            color=WAY if v == 0 else GREY,
        )
    base = y0 + k / 2
    hill = [(x0 + s * u, base + 0.95 * exp(-u * u)) for u in (-2.4 + 4.8 * i / n for i in range(n + 1))]
    c.path(hill, closed=True, color=WAY, width=1.2, fill=tint(WAY, 0.8))
    arrow(c, (x0, y0 + 0.02), (x0, base - 0.02), color=ENERGY, width=1.6)
    words(c, 9.6, 3.1, "where the atom can be found", pos="right", size=SMALL, color=WAY)
    c.segment((9.5, 3.05), (x0 + 0.75, base + 0.55), color=WAY, width=0.6)
    words(c, 9.6, 1.0, "half a step stays", pos="right", color=ENERGY)
    c.segment((9.5, 1.0), (x0 + 0.12, y0 + 0.3), color=ENERGY, width=0.6)
    c.segment((x0 - 3.3, y0), (x0 + 3.3, y0), color=GREY, width=0.6, dash="dashed")
    words(c, x0, 0.6, "place of the atom", size=SMALL)
    words(c, 0.4, 4.6, "open levels,", pos="right", size=SMALL, color=GREY)
    words(c, 0.4, 4.15, "all empty", pos="right", size=SMALL, color=GREY)
    words(c, 0.4, base, "at 0 K", pos="right", color=FACTOR)
