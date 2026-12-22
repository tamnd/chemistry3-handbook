"""P1, Chapter 12, fig:mag-methane-problem. What the carbon atom has, and what the molecule of methane shows."""

import math

from _p1_12 import body

from chb.figlib import FULL, figure


@figure("p1-12-methane-problem", size=(FULL, 2.35), kind="drawing",
        alt="On the left the orbitals of a carbon atom: a ball for 2s and three 2p orbitals at right angles, marked 90 "
            "degrees. On the right the molecule of methane with four equal bonds from the carbon atom, marked 109.5 degrees.")
def methane_problem(c):
    c.fixed = 1.0
    body(c, (0, 0), 1.0, (0, 1, 0), 0.55)
    c.label((0, -1.5), r"2\mathrm{s}", pos="below", gap=2)
    x = 3.7
    body(c, (x, 0), 0.0, (0.55, 0.35, -0.75), 0.45)
    body(c, (x, 0), 0.0, (1, 0, 0), 0.45)
    body(c, (x, 0), 0.0, (0, 1, 0), 0.45)
    c.path([(x + 0.42, 0), (x + 0.42, 0.42), (x, 0.42)], color="ink", width=0.9)
    c.text((x + 0.85, 0.95), "90°", pos="right", gap=5)
    c.label((x, -1.5), r"\text{three } 2\mathrm{p}", pos="below", gap=2)
    c.text((1.85, 1.75), "what the carbon atom has", pos="above", gap=2)
    x, r = 9.6, 1.35
    ends = {a: (x + r * math.cos(math.radians(a)), r * math.sin(math.radians(a))) for a in (90, 199.5, 300, 345)}
    for a in (90, 199.5):
        c.segment((x, 0), ends[a], color="ink", width=1.3)
    a = 300
    n = (-math.sin(math.radians(a)) * 0.11, math.cos(math.radians(a)) * 0.11)
    c.polygon([(x, 0), (ends[a][0] + n[0], ends[a][1] + n[1]), (ends[a][0] - n[0], ends[a][1] - n[1])], fill="ink",
              color="ink", width=0.4)
    a = 345
    for k in range(1, 9):
        q, h = k / 8, 0.11 * k / 8
        p = (x + q * (ends[a][0] - x), q * ends[a][1])
        n = (-math.sin(math.radians(a)) * h, math.cos(math.radians(a)) * h)
        c.segment((p[0] + n[0], p[1] + n[1]), (p[0] - n[0], p[1] - n[1]), color="ink", width=0.9)
    c.circle((x, 0), 0.24, fill="white", color=None)
    c.label((x, 0), r"\mathrm{C}", pos="center")
    for a, p in ends.items():
        c.label((x + (r + 0.22) * math.cos(math.radians(a)), (r + 0.22) * math.sin(math.radians(a))), r"\mathrm{H}", pos="center")
    arc = [(x + 0.55 * math.cos(math.radians(t)), 0.55 * math.sin(math.radians(t))) for t in range(92, 199, 3)]
    c.path(arc, color="ink", width=0.8)
    c.text((x - 0.45, 0.4), "109.5°", pos="left", gap=5)
    c.text((x, 1.75), "what methane shows", pos="above", gap=2)
