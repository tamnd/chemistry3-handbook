"""P1, Chapter 14, fig:sti-four-solids. Ice, salt, copper and quartz: what stands at the places, and what holds it."""

import math
import random

from _p1_14b import AWAY, S, ice_cut, inside, sixes, step

from chb.figlib import BACK, FULL, elements, figure, tint

COLOURS = "real"
@figure("p1-14-four-solids", size=(FULL, 2.0), panels=4, kind="structure",
        alt="Four square cuts. Ice: water molecules in rings of six with dashed lines between them. Salt: large minus ions "
            "and small plus ions in turn, like a chessboard. Copper: rows of plus cores in a shaded pool with small dots. "
            "Quartz: a net of rings, each silicon atom joined through an oxygen atom to the next, with bonds that go on over "
            "the edge.")
def four_solids(ice, salt, copper, quartz):
    ice_cut(ice)
    n, g = 6, S / 6
    for i in range(n):
        for j in range(n):
            p, plus = ((i + 0.5) * g, (j + 0.5) * g), (i + j) % 2
            elements.atom(salt, p, "Na" if plus else "Cl", r=0.4 if plus else 0.68, show="none")
            salt.text(p, "+" if plus else "−", size="footnotesize", pos="center", halo=False)
    copper.polygon([(0, 0), (S, 0), (S, S), (0, S)], fill=tint("#0F6868", 0.82), color=None, layer=BACK)
    rnd, cores = random.Random(2), []
    for j in range(6):
        for i in range(6):
            p = (0.62 + 1.12 * i + (0.0 if j % 2 else 0.3) - 0.15, 0.6 + 1.08 * j)
            if inside(p, 0.4):
                cores.append(p)
    for p in cores:
        elements.atom(copper, p, "Cu", r=0.36, show="none")
        copper.text(p, "+", size="footnotesize", pos="center", halo=False)
    dots = []
    while len(dots) < len(cores):
        q = (rnd.uniform(0.15, S - 0.15), rnd.uniform(0.15, S - 0.15))
        if all(math.dist(q, p) > 0.5 for p in cores) and all(math.dist(q, p) > 0.4 for p in dots):
            dots.append(q)
    for q in dots:
        copper.circle(q, 0.08, fill="ink", color=None)
    b = 1.5
    knots = [q for q in sixes(b) if inside(q, 0.3)]
    for x, y, kind in knots:
        for e in AWAY[kind]:
            quartz.segment((x, y), step((x, y), e, b / 2 if inside(step((x, y), e, b / 2), 0.1) else 0.55), color="muted", width=2.0)
    for x, y, kind in knots:
        for e in AWAY[kind]:
            q = step((x, y), e, b / 2)
            if inside(q, 0.1) and (kind == 0 or not inside(step((x, y), e, b), 0.3)):
                elements.atom(quartz, q, "O", r=0.25, show="none")
    for x, y, _ in knots:
        elements.atom(quartz, (x, y), "Si", r=0.34, show="none")
    for c, words in ((ice, "ice: molecules"), (salt, "salt: ions"), (copper, "copper: cores in a pool"), (quartz, "quartz: a net")):
        c.caption = words
        c.view(-0.15, S + 0.15, -0.15, S + 0.15)
