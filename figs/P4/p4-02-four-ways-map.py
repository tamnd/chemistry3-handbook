"""P4, Chapter 2, fig:fad-four-ways-map. Four ways to an order: a sign, what each asks of you, where it is blind."""

import math

from _p4_02 import BACK, FORWARD, FULL, HIDDEN, USED, card, dots, frame, left, page

from chb.figlib import figure

ROWS = (("Initial rates", USED, "many runs, all short", "later products"),
        ("Half-lives", HIDDEN, "one run to a quarter", "a second partner"),
        ("The whole run", FORWARD, "many points, far down", "nothing, if it is long"),
        ("Isolation", BACK, "a large excess", "all that is in excess"))


def sign(c, i, x, y, col):
    f = frame(c, (0, 4), (0, 1), (x, y, x + 2.2, y + 1.15))
    c.path([f(0, 1.08), f(0, 0), f(4.15, 0)], color="ink", width=0.7)
    if i == 0:
        for k in (0.35, 0.65, 1.0):
            f.curve(lambda t, k=k: k * left(1, t), 0, 4, color="#B6BDC8", width=0.7)
            c.segment(f(0, k), f(0.9, k * (1 - 0.9 * math.log(2))), color=col, width=1.5)
    elif i == 1:
        f.curve(lambda t: left(1, t), 0, 4, color="#B6BDC8", width=0.9)
        for t in (1, 2):
            c.helper(f(t, 0), f(t, 0.5 ** t))
            c.point(f(t, 0.5 ** t), color=col, r=2.2)
    elif i == 2:
        f.curve(lambda t: left(1, t), 0, 4, color="#B6BDC8", width=0.9)
        dots(c, f, [0.25 * k for k in range(17)], [left(1, 0.25 * k) for k in range(17)], color=col, r=1.5)
    else:
        c.segment(f(0, 0.9), f(4, 0.84), color="muted", width=1.2)
        f.curve(lambda t: 0.35 * left(1, t), 0, 4, color=col, width=1.6)


@figure("p4-02-four-ways-map", size=(FULL, 3.55), kind="three-views",
        alt="Four rows with a small graph each. Initial rates: first slopes of three runs; it asks for many short runs and is blind for later products. "
            "Half-lives: marks at a half and a quarter; it asks for one run to a quarter and is blind for a second partner. The whole run: many points on "
            "one curve; it asks for many points far down, and a long run leaves it no blind corner. Isolation: one partner stands still; it asks for a "
            "large excess and is blind for all that is in excess.")
def ways(c):
    page(c, FULL, 3.55)
    c.text((7.35, 8.6), "it asks for", pos="center", color="muted")
    c.text((11.45, 8.6), "it is blind for", pos="center", color="muted")
    for i, (name, col, needs, blind) in enumerate(ROWS):
        y = 6.55 - 2.08 * i
        card(c, 0.1, y - 0.2, FULL * 2.54 - 0.1, y + 1.7, color="light")
        sign(c, i, 0.45, y + 0.05, col)
        c.text((3.0, y + 0.75), name, pos="right", gap=0, color=col)
        c.text((7.35, y + 0.75), needs, pos="center")
        c.text((11.45, y + 0.75), blind, pos="center")
