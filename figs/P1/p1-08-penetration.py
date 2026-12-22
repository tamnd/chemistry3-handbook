"""P1, Chapter 8, fig:pul-penetration. Where a 2s and a 2p electron are, against the inner shell of lithium.

The two curves are those of the hydrogen atom, r^2 R(r)^2 for n = 2. The inner shell is a 1s cloud with the effective
charge 2.7 of the rules of Slater, up to the ball that holds 90 percent of it.
"""

import math

from _p1_08 import A0, CLOUD, PULL, PUSH

from chb.figlib import FULL, figure, tint
from chb.figlib import physics as ph


def s2(r):
    x = r / A0
    return x * x * (2 - x) ** 2 * math.exp(-x) / 8


def p2(r):
    x = r / A0
    return x ** 4 * math.exp(-x) / 24


def inside(f, r, n=4000):
    """The chance to find the electron nearer than r."""
    h = r / n
    return sum(f((k + 0.5) * h) for k in range(n)) * h / A0


def ball(z, share):
    """The radius of the ball that holds this share of a 1s cloud."""
    r = 0.0
    while 1 - math.exp(-2 * z * r / A0) * (1 + 2 * z * r / A0 + 2 * (z * r / A0) ** 2) < share:
        r += 0.01
    return r


INNER = ball(2.7, 0.9)
assert abs(inside(s2, 3000) - 1) < 1e-4 and abs(inside(p2, 3000) - 1) < 1e-4
assert round(INNER) == 52
IN_S, IN_P = 100 * inside(s2, INNER), 100 * inside(p2, INNER)
assert f"{IN_S:.1f}" == "3.4" and f"{IN_P:.2f}" == "0.34", (IN_S, IN_P)


@figure("p1-08-penetration", size=(FULL, 2.7), kind="graph",
        alt="Two curves of the chance to find an electron against its distance from the nucleus, from 0 to 700 pm. The 2p "
            "curve has one hill at 210 pm. The 2s curve has its large hill farther out, at 277 pm, and a small hill at "
            "40 pm, inside the shaded inner shell that ends at 52 pm.")
def penetration(c):
    f = ph.Frame(c, (0, 700), (0, 0.22), box=(0, 0, 11, 4.6))
    c.polygon([f(0, 0), f(INNER, 0), f(INNER, 0.22), f(0, 0.22)], fill=tint(CLOUD, 0.6), color="none", width=0)
    f.axes("r", r"\text{chance}", "pm", "", xticks=range(0, 701, 100), yticks=[], grid=False)
    f.curve(p2, color=PUSH, dash="dashed")
    f.curve(s2, color=PULL)
    c.label(f(212, p2(212)), r"2\mathrm{p}", pos="above", color=PUSH, gap=4)
    c.label(f(360, s2(360)), r"2\mathrm{s}", pos="above right", color=PULL, gap=4)
    c.arrow(f(64, 0.168), f(43, 0.057), color=PULL, width=1.0)
    c.text(f(60, 0.176), "small hill", pos="right", color=PULL, size="footnotesize", gap=1)
    c.text(f(INNER, 0.21), "inner shell", pos="right", size="footnotesize", gap=3)
