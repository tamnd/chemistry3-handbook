"""B1, Chapter 7, fig:enz-problem-hands. A pocket from above and two drawings of alanine at pH 7.4. The hands are checked by a computation."""

import math

import numpy as np
from _b1 import MINUS, OILY, PLUS, PROTEIN, STRUT, badge, page, tint
from _b1_07 import wedge
from chb.figlib import FULL, figure

W = 0.95 * FULL
PLACES = [(90, "plus", "COO^-"), (-30, "oily", "CH_3"), (210, "minus", "NH_3^+")]                          # clockwise from the top, seen from above
DRAWINGS = [("1", {"COO": 90, "NH3": -30, "CH3": 210}, 1), ("2", {"COO": 90, "NH3": -30, "CH3": 210}, -1)]  # angles on paper; 1: H towards you
TEXT = {"COO": ("C", r"COO^-"), "NH3": ("N", r"NH_3^+"), "CH3": ("C", r"CH_3")}


def hand(angles, h):
    """L when COO, R, N run clockwise with the H towards the eye (CORN)."""
    a, b, d = (np.array([math.cos(math.radians(angles[g])), math.sin(math.radians(angles[g])), -0.33 * h]) for g in ("COO", "CH3", "NH3"))
    return "L" if h * np.cross(b - a, d - a)[2] * 1.0 < 0 and h > 0 or h < 0 and np.cross(b - a, d - a)[2] > 0 else "D"


assert [hand(a, h) for _, a, h in DRAWINGS] == ["D", "L"]


@figure("b1-07-problem-hands", size=(W, 2.1), kind="structure",
        alt="Left, a round pocket from above with three places. Clockwise from the top: a place with a plus for COO minus, an oily place for CH3, a place with a minus for NH3 "
            "plus. Right, two drawings of alanine with the same order on paper: COO minus at the top, NH3 plus at the lower right, CH3 at the lower left. In drawing 1 "
            "the H is on a wedge towards you. In drawing 2 it is on a dashed bond.")
def draw(c):
    page(c, W, 2.1)
    x, y = 2.35, 3.05
    c.circle((x, y), 2.1, n=90, fill=tint(PROTEIN, 0.72), color=PROTEIN, width=0.9)
    c.circle((x, y), 1.82, n=90, fill="white", color=PROTEIN, width=0.7)
    for a, kind, word in PLACES:
        p = (x + 1.0 * math.cos(math.radians(a)), y + 1.0 * math.sin(math.radians(a)))
        badge(c, kind, *p, r=0.26)
        q = (p[0], p[1] - 0.52)
        c.label(q, rf"\mathrm{{{word}}}", pos="center", color={"plus": PLUS, "oily": OILY, "minus": MINUS}[kind])
    c.text((x, 0.5), STRUT + "the pocket")
    for k, (name, angles, h) in enumerate(DRAWINGS):
        x = 6.75 + 3.75 * k
        c.circle((x, y), 0.06, n=20, fill="ink", color=None)
        for g, a in angles.items():
            d = 1.05
            q = (x + d * math.cos(math.radians(a)), y + d * math.sin(math.radians(a)))
            u = 0.2 / d
            c.segment((x, y), (q[0] - u * (q[0] - x), q[1] - u * (q[1] - y)), color="ink", width=1.1)
            left = g == "CH3"
            word = {"CH3": "H_3C"}.get(g, TEXT[g][1])
            c.label((q[0] + (0.11 if left else -0.11), q[1]), rf"\mathrm{{{word}}}", pos="left" if left else "right", gap=0)
        q = (x - 0.8, y + 0.58)
        wedge(c, (x, y), q, h, 0.21)
        c.label(q, r"\mathrm{H}", pos="center")
        c.text((x, 0.5), STRUT + "drawing " + name)
