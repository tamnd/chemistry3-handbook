"""T4, Chapter 12, Section 3. A cage with a window, as an idea."""

import math

from _t4_12 import FULL, GREY, MARK, arrow, elements, figure, mol, page, says, tint, words

H = 2.6


@figure("t4-12-cage-that-makes-alkenes", size=(FULL, H), kind="drawing",
        alt="A round cage in a grey solid with a narrow window on the left and one on the right. Three molecules of methanol come from the left. Ethene and propene leave to the right. Inside the cage is a ring of six carbon atoms with two side arms. It is wider than the window.")
def way(c):
    page(c, FULL, H)
    c.path([(4.2, 0.4), (9.3, 0.4), (9.3, 6.0), (4.2, 6.0)], closed=True, color=None, width=0, fill=tint(GREY, 0.55))
    c.circle((6.75, 3.2), 2.05, color="ink", width=1.4, fill="#ffffff")
    for x0, x1 in ((4.15, 4.85), (8.65, 9.35)):
        c.path([(x0, 2.75), (x1, 2.75), (x1, 3.65), (x0, 3.65)], closed=True, color=None, width=0, fill="#ffffff")
        c.segment((x0 + 0.05, 2.75), (x1 - (0.0 if x0 < 6 else 0.05), 2.75), width=1.4)
        c.segment((x0 + 0.05, 3.65), (x1 - (0.0 if x0 < 6 else 0.05), 3.65), width=1.4)
    r = 0.27
    ring = [(6.75 + 1.55 * r * math.cos(math.radians(60 * k)), 3.2 + 1.55 * r * math.sin(math.radians(60 * k))) for k in range(6)]
    arms = [(6.75 + s * 3.1 * r, 3.2) for s in (1, -1)]
    for k in (1, 2, 4, 5):
        a = math.radians(60 * k)
        elements.atom(c, (6.75 + 2.85 * r * math.cos(a), 3.2 + 2.85 * r * math.sin(a)), "H", r=0.62 * r, show="mark")
    for s, p in zip((1, -1), arms):
        for t in (-70, 0, 70):
            a = math.radians(t if s > 0 else 180 + t)
            elements.atom(c, (p[0] + 1.35 * r * math.cos(a), p[1] + 1.35 * r * math.sin(a)), "H", r=0.62 * r, show="mark")
    for p in ring + arms:
        elements.atom(c, p, "C", r=r, show="mark")
    words(c, 6.75, 1.75, "too wide", colour="mutedtext")
    for x, y, t in ((0.9, 4.6, 20), (1.7, 3.2, -10), (0.8, 1.9, 40)):
        mol(c, x, y, "CH3OH", 0.27, turn=t)
    words(c, 1.4, 0.8, "methanol")
    arrow(c, [(2.7, 3.2), (4.5, 3.2)], colour="ink", width=1.6)
    arrow(c, [(9.0, 3.2), (10.6, 3.2)], colour="ink", width=1.6)
    mol(c, 11.7, 4.3, "C2H4", 0.27, turn=15)
    words(c, 11.7, 5.2, "ethene")
    q = (11.7, 2.2)
    for u, v, s in ((-1.4, -0.35, "C"), (0, 0.35, "C"), (1.4, -0.35, "C"), (-2.0, 0.85, "H"), (-2.1, -1.45, "H"), (0, 1.7, "H"), (2.55, 0.3, "H"), (1.95, -1.55, "H"), (0.75, -1.45, "H")):
        if s == "H":
            elements.atom(c, (q[0] + r * u, q[1] + r * v), "H", r=0.62 * r, show="mark")
    for u, v in ((-1.4, -0.35), (0, 0.35), (1.4, -0.35)):
        elements.atom(c, (q[0] + r * u, q[1] + r * v), "C", r=r, show="mark")
    words(c, 11.7, 1.2, "propene")
    says(c, 13.3, 0.35, "drawn as an idea")
