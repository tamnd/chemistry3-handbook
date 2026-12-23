"""E1, Chapter 14, fig:day-stop-signs. Six signs that stop a plan: a cleaner, a medicine, a body, a flame, a closed vessel, no label."""

import math

from _e1 import page
from _e1_14 import STOP, box, say

from chb.figlib import FILL, FULL, figure, tint


def octagon(c, p, r):
    c.path([(p[0] + r * math.cos(math.radians(22.5 + 45 * k)), p[1] + r * math.sin(math.radians(22.5 + 45 * k))) for k in range(8)], closed=True, color=STOP, width=2.6,
           fill="white", layer=FILL)


def bottle(c, x, y, s=1.0, fill="#DCE7F5"):
    c.path([(x + s * u, y + s * v) for u, v in ((-0.32, 0), (0.32, 0), (0.32, 0.62), (0.12, 0.85), (-0.12, 0.85), (-0.32, 0.62))], closed=True, color="ink", width=0.9, fill=fill)
    box_top = [(x + s * u, y + s * v) for u, v in ((-0.15, 0.85), (0.15, 0.85), (0.15, 1.05), (-0.15, 1.05))]
    c.path(box_top, closed=True, color="ink", width=0.9, fill="#6B7280")


@figure("e1-14-stop-signs", size=(FULL, 3.05), kind="drawing",
        alt="Six red signs with eight corners. A spray bottle: a cleaner. A strip of tablets: a medicine. A person: a body. A flame: a flame. A jar with a tight "
            "lid and arrows inside it: a closed vessel. A bottle with a question mark: no label.")
def stop_signs(c):
    page(c, FULL, 3.05)
    names = ("a cleaner", "a medicine", "a body", "a flame", "a closed vessel", "no label")
    at = [(2.3 + 4.45 * (k % 3), 6.1 - 3.75 * (k // 3)) for k in range(6)]
    for p, name in zip(at, names, strict=True):
        octagon(c, p, 1.4)
        say(c, p[0], p[1] - 1.72, name)
    x, y = at[0]
    bottle(c, x + 0.1, y - 0.75, 1.15)
    c.path([(x - 0.35, y + 0.6), (x + 0.4, y + 0.6), (x + 0.4, y + 0.42), (x - 0.35, y + 0.42)], closed=True, color="ink", width=0.9, fill="#6B7280")
    for d in (-0.16, 0, 0.16):
        c.segment((x - 0.45, y + 0.51 + 0.4 * d), (x - 0.85, y + 0.51 + 1.6 * d), color="#0284C7", width=1.2)
    x, y = at[1]
    c.rounded_rect(x - 0.8, y - 0.5, x + 0.8, y + 0.5, 0.08, color="ink", width=0.9, fill="#D5D9DF")
    for i in range(3):
        for j in range(2):
            c.circle((x - 0.5 + 0.5 * i, y - 0.22 + 0.44 * j), 0.16, color="ink", width=0.7, fill="white")
    x, y = at[2]
    c.circle((x, y + 0.65), 0.24, color="ink", width=1.0, fill="#D9A27E")
    c.path([(x - 0.3, y + 0.3), (x + 0.3, y + 0.3), (x + 0.24, y - 0.3), (x - 0.24, y - 0.3)], closed=True, color="ink", width=1.0, fill="#9CA3AF")
    for m in (-1, 1):
        c.segment((x + 0.33 * m, y + 0.25), (x + 0.6 * m, y - 0.3), color="ink", width=2.2)
        c.segment((x + 0.13 * m, y - 0.3), (x + 0.18 * m, y - 0.95), color="ink", width=2.6)
    x, y = at[3]
    for s, fill in ((1.0, "#F59E0B"), (0.55, "#FDE68A")):
        c.path([(x + s * u, y - 0.8 + s * v) for u, v in ((0, 0), (0.45, 0.15), (0.58, 0.6), (0.35, 1.05), (0.25, 0.85), (0.05, 1.6), (-0.3, 1.0), (-0.55, 0.6), (-0.4, 0.15))],
               closed=True, color="ink" if s == 1 else None, width=0.9, fill=fill)
    x, y = at[4]
    c.rounded_rect(x - 0.6, y - 0.8, x + 0.6, y + 0.55, 0.08, color="ink", width=1.1, fill=tint("#0284C7", 0.88))
    c.rounded_rect(x - 0.68, y + 0.55, x + 0.68, y + 0.8, 0.05, color="ink", width=1.0, fill="#6B7280")
    for a in range(0, 360, 60):
        u = (math.cos(math.radians(a + 30)), math.sin(math.radians(a + 30)))
        c.arrow((x + 0.12 * u[0], y - 0.12 + 0.12 * u[1]), (x + 0.5 * u[0], y - 0.12 + 0.5 * u[1]), color=STOP, width=1.2)
    x, y = at[5]
    bottle(c, x, y - 0.85, 1.6)
    box(c, x - 0.32, y - 0.6, x + 0.32, y + 0.02, width=0.7)
    c.label((x, y - 0.29), "?", pos="center", math=False)
