"""M2, Chapter 4: the lab with clay balls, two problems and the summary."""

import itertools
import math

from _m2_04 import *  # noqa: F403
from _m2_04 import (EIGHT, FCC, FOUR, FULL, GREY, HIGH, LARGE, MIDDLES, NIGHT, ONE, SMALL, STACK, TYPES, W, Solid, company, cross, el, even, hook, layer,
                    lines, np, page, panels, put, tint, words)
from chb.figlib import figure

CLAY = "#D6A77A"


@figure("m2-04-lab-ball-in-the-hole", size=(FULL, 3.0), kind="drawing",
        alt="Three steps. Step 1: three clay balls touch in a triangle, seen from above. Step 2: a small ball lies in the middle of the triangle. Step 3: three more balls lie on top, turned, so that the small ball is inside. Under it three trials: a ball that is too small rattles, one that fits, and one that is too large and pushes the large balls apart.")
def lab(c):
    page(c, FULL, 3.0)
    x = panels(c, even(3), 1.15, 6.85, ("1. three touch", "2. a small one", "3. three on top"))
    k = 1.75
    low = layer("A", 0, [(0, 0), (1, 0), (0, 1)])
    mid = sum(low) / 3
    high = [np.array([2 * mid[0] - p[0], 2 * mid[1] - p[1], HIGH]) for p in low]
    hole = mid + (0, 0, HIGH / 2)
    assert all(abs(np.linalg.norm(p - hole) - math.sqrt(0.5)) < 1e-9 for p in low + high)
    for i, m in enumerate(x):
        s = Solid(c, (m, 3.95), k, 0, 90, middle=tuple(mid))
        for p in low:
            s.disc(p, CLAY, 0.5)
        if i:
            s.disc(hole, el.colour("Cu") if i == 1 else LARGE, 0.207)
        s.paint()
        if i == 2:
            for p in high:
                q = s.on(p)
                c.circle(q, 0.5 * k, fill=tint(CLAY, 0.35), color="#475569", width=0.8, opacity=0.55)
            c.circle(s.on(hole), 0.207 * k, color=LARGE, width=1.4, dash="dashed")
    for m, t in zip(x, ("20 g each", "try 0.5, 1.5 and 3 g", "do all six still touch?"), strict=True):
        words(c, m, 0.55, t)


@figure("m2-04-lab-paper-form", size=(FULL, 2.3), kind="drawing",
        alt="Two paper forms. Left: four large circles in a square that touch, and a small circle in the middle that touches all four. Right: three large circles that touch, and a smaller circle in the middle.")
def paper(c):
    page(c, FULL, 2.3)
    x = panels(c, even(2), 0.95, 5.1, ("four circles", "three circles"))
    r = 0.92
    at = np.array([x[0], 3.02])
    for a, b in itertools.product((-1, 1), repeat=2):
        c.circle(at + r * np.array([a, b]), r, fill=tint(CLAY, 0.35), color=NIGHT, width=0.8)
    c.circle(at, r * (math.sqrt(2) - 1), fill=tint(LARGE, 0.4), color=LARGE, width=1.0)
    at = np.array([x[1], 2.75])
    for t in range(3):
        a = math.pi / 2 + t * 2 * math.pi / 3
        c.circle(at + r * 2 / math.sqrt(3) * np.array([math.cos(a), math.sin(a)]), r, fill=tint(CLAY, 0.35), color=NIGHT, width=0.8)
    c.circle(at, r * (2 / math.sqrt(3) - 1), fill=tint(SMALL, 0.4), color=SMALL, width=1.0)
    words(c, x[0], 0.45, "small circle: 0.414 of the large one")
    words(c, x[1], 0.45, "small circle: ?")


@figure("m2-04-problem-odd-filling", size=(FULL, 2.45), kind="crystal",
        alt="Three cubes with the same stack of grey balls at the corners and in the middle of the faces. Cube 1: orange balls in all eight small holes. Cube 2: orange balls in four small holes, two low and two high, none above another. Cube 3: orange balls in the four lower small holes, the four upper ones are empty.")
def odd(c):
    page(c, FULL, 2.45)
    x = panels(c, even(3), 0.1, 5.55, ("1", "2", "3"))
    stack = {tuple(np.array(p, float) + r) for p in FCC for r in itertools.product((0, 1), repeat=3) if max(np.array(p) + r) <= 1}
    for m, g in zip(x, (EIGHT, FOUR, [p for p in EIGHT if p[2] < 0.5]), strict=True):
        s = Solid(c, (m, 2.85), 2.35, 12, 28)
        s.box(width=0.6)
        for p in stack:
            s.disc(p, STACK["C"], 0.085)
        for p in g:
            s.disc(p, SMALL, 0.065)
        s.paint()


@figure("m2-04-problem-linked-octahedra", size=(FULL, 2.6), kind="structure",
        alt="Three endless chains of octahedra, three links of each. Chain 1: each octahedron shares two opposite corners. Chain 2: each shares two opposite edges. Chain 3: each shares two opposite faces.")
def chain(c):
    page(c, FULL, 2.6)
    x = panels(c, even(3), 0.1, 5.95, ("chain 1", "chain 2", "chain 3"))
    octa = np.array([(1, 0, 0), (-1, 0, 0), (0, 1, 0), (0, -1, 0), (0, 0, 1), (0, 0, -1)], float)
    r, q = math.sqrt(0.5), math.sqrt(2 / 3)
    lie = octa @ np.array([[r, 0, r], [0, 1, 0], [-r, 0, r]])
    stand = np.array([(q * math.cos(a + (z < 0) * math.pi), q * math.sin(a + (z < 0) * math.pi), z / math.sqrt(3))
                      for z in (1, -1) for a in (0.3, 0.3 + 2 * math.pi / 3, 0.3 + 4 * math.pi / 3)])
    for m, pts, step, turn, k in zip(x, (octa, lie, stand), (2.0, math.sqrt(2), 2 / math.sqrt(3)), (20, 25, 0), (0.78, 1.0, 1.1), strict=True):
        s = Solid(c, (m, 3.0), k, turn, 14, middle=(0, 0, 0))
        sets = []
        for i in (-1, 0, 1):
            flip = np.array([1, 1, -1]) if i and step < 1.2 else 1
            body = pts * flip + (0, 0, i * step)
            sets.append(body)
            s.body(body, LARGE if i else ONE, opacity=0.6)
        both = [p for p in sets[1] if min(np.linalg.norm(p - v) for v in sets[2]) < 1e-6]
        assert len(both) == {2.0: 1, math.sqrt(2): 2}.get(step, 3)
        s.paint()


@figure("m2-04-summary-holes", size=(FULL, 2.35), kind="drawing",
        alt="Four cubes in a row. The first has only the grey balls of a cubic stack. In the second the large holes are marked with dashed rings. In the third they are filled. In the fourth four of the filled holes are drawn as octahedra that share edges.")
def summary(c):
    page(c, FULL, 2.35)
    x = panels(c, even(4), 0.95, 5.25, ("a stack", "its holes", "filled", "linked"))
    t = TYPES["salt"]
    for i, m in enumerate(x):
        s = Solid(c, (m, 3.1), 1.75 if i < 3 else 1.3, 14, 27, middle=(0.5,) * 3 if i < 3 else (0.72,) * 3)
        s.box(width=0.6)
        if i < 3:
            for p in itertools.product((0, 0.5, 1), repeat=3):
                if (2 * sum(p)) % 2 == 0:
                    s.disc(p, STACK["C"], 0.09)
                elif i == 1:
                    s.hole(p, LARGE, 0.07)
                elif i == 2:
                    s.disc(p, LARGE, 0.07)
        else:
            for g in [*MIDDLES[:3], (0.5, 0.5, 0.5), (1, 0.5, 1), (0.5, 1, 1), (1, 1, 0.5)][3:]:
                s.body(company(t, np.array(g, float)), LARGE, opacity=0.6, width=0.5)
        s.paint()
    for m, text in zip(x, ("cubic, A B C", "one large for a ball", "all large holes", "edges shared"), strict=True):
        words(c, m, 0.45, text)


_ = (GREY, cross, hook, lines, put)
