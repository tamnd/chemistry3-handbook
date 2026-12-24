"""B1, Chapter 10, fig:swe-slide. The turn of light against the share of alpha. The moving figure is interactive/b1-10-slide-the-mixture."""

import math

from _b1 import page
from _b1_10 import ALPHA, BETA, CENTRE, GREY, Frame, heading, minus, say
from chb.figlib import FULL, figure

H = 2.6
A, B, END, RT = 112.2, 18.7, 52.6, 2.479
SHARE = (END - B) / (A - B)


def turn(x):
    return B + (A - B) * x


def energy(x):
    """How far alpha lies above beta when this share is the end."""
    return RT * math.log((1 - x) / x)


assert round(SHARE, 3) == 0.363 and round(energy(SHARE), 2) == 1.40


@figure("b1-10-slide-the-mixture", size=(FULL, H), kind="graph",
        alt="A graph of the turn of light against the share of alpha from 0 to 1. The straight line goes from 18.7 at the share 0 to 112.2 at the share 1. A mark at the share 0.363 goes up to the line and then left to 52.6. A table beside it gives the share, the turn and the energy: 0.2 with 37.4 and 3.44 kilojoules per mole, 0.363 with 52.6 and 1.40, 0.5 with 65.5 and 0, 0.8 with 93.5 and minus 3.44.")
def f(c):
    page(c, FULL, H)
    f = Frame(c, (1.3, 1.25, 7.6, 5.75), (0, 1), (0, 120), (0, 0.2, 0.4, 0.6, 0.8, 1), (0, 40, 80, 120), r"share of $\alpha$", "turn of light in degrees")
    c.segment(f(SHARE, 0), f(SHARE, END), color=CENTRE, width=1.0, dash="dashed")
    c.segment(f(SHARE, END), f(0, END), color=CENTRE, width=1.0, dash="dashed")
    c.segment(f(0, B), f(1, A), color="ink", width=1.9)
    for x, colour in ((0, BETA), (1, ALPHA), (SHARE, CENTRE)):
        c.circle(f(x, turn(x)), 0.1, color="white", width=0.6, fill=colour)
    q = f(0, B)
    say(c, q[0] + 0.35, q[1] - 0.05, r"pure $\beta$", BETA, "right")
    q = f(1, A)
    say(c, q[0] - 0.3, q[1] + 0.12, r"pure $\alpha$", ALPHA, "left")
    q = f(SHARE, END)
    say(c, q[0] + 0.25, q[1] - 0.2, "glucose in water", CENTRE, "right")
    xs = (8.95, 10.65, 12.45)
    for x, w, w2 in zip(xs, ("share", "turn", "energy"), (r"of $\alpha$", "degrees", "kJ/mol"), strict=True):
        heading(c, x, 5.35, w)
        say(c, x, 4.85, w2, GREY)
    c.segment((8.25, 4.5), (13.2, 4.5), color="light", width=0.8)
    for k, x in enumerate((0.2, SHARE, 0.5, 0.8)):
        ink = CENTRE if x == SHARE else "ink"
        y = 4.05 - 0.6 * k
        e = energy(x)
        for u, w in zip(xs, (f"{x:.3f}" if x == SHARE else f"{x:g}", f"{turn(x) + 1e-9:.1f}", "0" if abs(e) < 1e-9 else minus(1).replace("1", "") + f"{e:.2f}" if e > 0 else "$-$" + f"{-e:.2f}"), strict=True):
            say(c, u, y, w, ink)
    say(c, 10.7, 1.35, r"energy: how far $\alpha$ lies above $\beta$", GREY)
