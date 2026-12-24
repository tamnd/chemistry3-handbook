"""O2, Chapter 6, fig:alp-three-views. One liquid seen by the eye, as molecules, and as an equation."""

import math
import random

from _o2 import page
from _o2_01 import say
from _o2_06 import ETHANAL, ETHENOL, HOP, S, forms, panel

from chb.figlib import FULL, figure

H = 2.35


@figure("o2-06-three-views-enol", size=(FULL, H), aspect="auto", kind="three-views",
        alt="Three fields. What you see: a glass with a clear liquid at rest. What the molecules do: many small keto forms of ethanal and one enol form with a red mark; an arrow says that they change. "
            "What we write: the keto form, a sign of a balance that is short to the right, and the enol form. The H atom that moves is marked in both.")
def views(c):
    page(c, FULL, H)
    for k, words in enumerate(("What you see", "What the molecules do", "What we write")):
        x = 0.05 + 4.5 * k
        panel(c, x, 0.65, x + 4.35, 5.85)
        say(c, x + 2.17, 0.3, words)
    c.path([(1.25, 1.35), (3.2, 1.35), (3.35, 4.0), (1.1, 4.0)], color=None, closed=True, fill="#E6F0F8")
    c.path([(0.98, 5.1), (1.25, 1.2), (3.2, 1.2), (3.47, 5.1)], color="ink", width=1.3)
    c.segment((1.07, 4.0), (3.38, 4.0), color="muted", width=0.8)
    rnd = random.Random(4)
    ink = {0: "#4B5563", 1: "#4B5563", 2: "#BE123C"}

    def small(x, y, turn, enol):
        a, b = math.cos(turn), math.sin(turn)
        at = [(x + 0.36 * (a * p - b * q), y + 0.36 * (b * p + a * q)) for p, q in ((-S, -0.3), (0, 0.2), (S * 0.75, 0.85))]
        c.segment(at[0], at[1], color="ink", width=2.6 if enol else 1.0)
        c.segment(at[1], at[2], color="ink", width=1.0 if enol else 2.6)
        for k, p in enumerate(at):
            c.circle(p, 0.115, color="ink", width=0.5, fill=ink[k])
        q = at[2] if enol else at[0]
        u = (0.2 * a, 0.2 * b) if enol else (-0.2 * a, -0.2 * b)
        c.circle((q[0] + u[0], q[1] + u[1]), 0.075, color="ink", width=0.5, fill=HOP if enol else "white")

    for j in range(5):
        for i in range(4):
            x, y = 5.2 + 1.08 * i, 1.29 + 0.97 * j
            small(x, y, rnd.uniform(0, 6.28), enol=(i, j) == (2, 2))
    c.circle((5.2 + 1.08 * 2, 1.29 + 0.97 * 2), 0.5, color=HOP, width=1.1)
    forms(c, ETHANAL, 11.2, 4.75, 0.72, 1)
    forms(c, ETHENOL, 11.2, 2.05, 0.72, 5)
    c.path([(11.12, 3.05), (11.12, 3.75), (11.02, 3.57)], color="ink", width=0.9)
    c.path([(11.28, 3.6), (11.28, 3.2), (11.38, 3.36)], color="ink", width=0.9)
    say(c, 12.35, 5.45, "keto")
    say(c, 12.35, 1.15, "enol")
