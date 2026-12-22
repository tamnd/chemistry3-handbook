"""S13, Chapter 5, fig:fla-only-at-school. The bench of a teacher, with the four things that a kitchen does not have."""

import math

from _s13 import page
from _s13_05 import FLAME, burner, flame

from chb.figlib import FULL, figure, tint


@figure("s13-05-only-at-school", size=(FULL, 2.8), kind="drawing",
        alt="A bench seen from the side. On the left a teacher with glasses and a coat stands behind the bench. In the middle a small burner with a yellow flame. A clear screen stands between the burner "
            "and three pupils on the right, who sit far away. Four numbers mark the screen, the glasses, the empty bench and the distance.")
def bench(c):
    page(c, FULL, 2.8)
    top = 2.3
    c.segment((0.6, top), (8.0, top), color="ink", width=2.2)
    for x in (1.0, 7.6):
        c.segment((x, top), (x, 0.9), color="ink", width=1.6)
    c.segment((0.1, 0.9), (13.3, 0.9), color="muted", width=0.8)
    # the teacher
    c.path([(1.35, top + 0.03), (2.75, top + 0.03), (2.5, 4.35), (1.6, 4.35)], closed=True, color="ink", width=0.9, fill="white")
    c.segment((2.45, 4.0), (3.5, 3.55), color="ink", width=1.4)
    c.segment((3.5, 3.55), (4.75, 4.15), color="ink", width=1.0)
    c.circle((2.05, 4.95), 0.52, color="ink", fill="light", width=0.9)
    c.rounded_rect(2.02, 4.88, 2.62, 5.18, 0.08, color="#1D4ED8", fill=tint("#1D4ED8", 0.8), width=1.1)
    c.segment((1.55, 5.05), (2.02, 5.05), color="#1D4ED8", width=1.1)
    # burner, flame and screen
    burner(c, 4.95, 3.65, h=1.1)
    flame(c, 4.95, 3.65, 0.8, FLAME["gas"], w=0.24)
    flame(c, 4.95, 4.2, 1.35, FLAME["Na"], w=0.33)
    c.path([(6.55, top + 0.04), (6.75, top + 0.04), (6.75, 6.0), (6.55, 6.0)], closed=True, color="#0F766E", fill=tint("#0F766E", 0.85), width=1.0)
    # the pupils
    for x in (10.6, 11.7, 12.8):
        c.circle((x, 3.35), 0.34, color="ink", fill="light", width=0.8)
        c.path([(x + 0.45 * math.cos(a), 2.0 + 0.95 * math.sin(a)) for a in [math.pi * k / 16 for k in range(17)]], closed=True, color="ink", width=0.8, fill="white")
        c.segment((x - 0.5, 1.98), (x + 0.5, 1.98), color="ink", width=1.4)
        c.segment((x, 1.98), (x, 0.9), color="ink", width=1.0)
    c.arrow((8.3, 1.45), (6.9, 1.45), color="ink", width=0.8)
    c.arrow((8.3, 1.45), (10.0, 1.45), color="ink", width=0.8)
    for n, p, to in ((1, (7.35, 6.2), (6.78, 5.8)), (2, (3.1, 5.9), (2.6, 5.15)), (3, (5.95, 1.6), (5.8, 2.26)), (4, (8.4, 1.95), None)):
        if to:
            c.segment(p, to, color="muted", width=0.6)
        c.circle(p, 0.25, color="ink", fill="white", width=0.8)
        c.label(p, str(n), pos="center", size="footnotesize")
    for k, t in enumerate(("1: a clear screen", "2: safety glasses", "3: no bottle on the bench", "4: a distance of some metres")):
        c.text((8.6, 6.55 - 0.48 * k), r"\strut " + t, pos="right", gap=0)
