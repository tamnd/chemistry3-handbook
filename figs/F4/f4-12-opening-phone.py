"""F4, Chapter 12, fig:smi-opening. Four moments of a line for caffeine that is read aloud: the signs so far, and the drawing so far."""

import numpy as np
from _f4_12 import MARK, line, molecules, page, steps, tint, write

from chb.figlib import FULL, figure
from chb.figlib import elements as el

CAFFEINE = molecules.structure("structures/caffeine.yaml")
WALK = [1, 2, 3, 4, 5, 6, 7, 8, 9, 11, 12, 13, 14, 10]
LINE = write(CAFFEINE, WALK, cuts=[(2, 6), (5, 13)])
assert "".join(t.text for t in LINE) == "CN1C=NC2=C1C(=O)N(C(=O)N2C)C" and len(LINE) == 28
STOPS = (6, 11, 23, 28)              # how many signs are said in each frame


def drawn(tokens):
    """The atoms and the bonds that the friend has on her paper after these signs."""
    atoms, pairs = steps(tokens)
    rings = {}
    for t in tokens:
        if t.kind == "ring":
            if t.text in rings:
                pairs = [*pairs, (rings.pop(t.text), t.atom)]
            else:
                rings[t.text] = t.atom
    return set(atoms), {frozenset(p) for p in pairs}


@figure("f4-12-opening-phone", size=(FULL, 2.95), aspect="auto", kind="story",
        alt="Four frames. In each frame a speech bubble has the signs of a line that are said so far, and a sheet of paper under it has the "
            "drawing so far. After 6 signs the sheet has a chain of four atoms. After 11 signs a ring of five atoms is closed. After 23 signs "
            "most of a second ring is there. After all 28 signs the sheet shows the whole of caffeine: 14 atoms in two rings that share a side.")
def opening_phone(c):
    page(c, FULL, 2.95)
    xy = np.asarray(CAFFEINE.xy, float) * 0.56
    xy -= (xy.min(axis=0) + xy.max(axis=0)) / 2
    for k, n in enumerate(STOPS):
        x, w = 0.05 + 3.38 * k, 3.22
        c.rounded_rect(x, 4.65, x + w, 7.4, 0.25, fill=tint(MARK, 0.9), color=MARK, width=0.9)
        c.polygon([(x + 0.5, 4.68), (x + 0.95, 4.68), (x + 0.45, 4.25)], fill=tint(MARK, 0.9), color=None)
        c.path([(x + 0.5, 4.65), (x + 0.45, 4.25), (x + 0.95, 4.65)], color=MARK, width=0.9)
        for row in range(3):
            part = LINE[row * 10:min(n, row * 10 + 10)]
            old = STOPS[k - 1] if k else 0
            if part:
                line(c, x + 0.2, 6.95 - 0.75 * row, part, pitch=0.285, shade=lambda t, o=LINE[:old]: "#64748B" if any(t is u for u in o) else "ink")
        c.path([(x + 0.1, 0.6), (x + w - 0.1, 0.6), (x + w - 0.1, 4.0), (x + 0.1, 4.0)], closed=True, fill="white", color="#94A3B8", width=0.9)
        atoms, pairs = drawn(LINE[:n])
        mid = np.array([x + w / 2, 2.3])
        for b in CAFFEINE.bonds:
            if frozenset((b.a + 1, b.b + 1)) in pairs:
                u, v = xy[b.a] + mid, xy[b.b] + mid
                d = (v - u) / np.hypot(*(v - u))
                m = np.array([-d[1], d[0]])
                for s in {1: (0,), 2: (-0.045, 0.045)}[b.order]:
                    c.segment(u + s * m, v + s * m, color="ink", width=1.0)
        for a in atoms:
            s = CAFFEINE.atoms[a - 1].symbol
            c.circle(xy[a - 1] + mid, 0.17, n=36, fill="white", color=None)
            c.text(xy[a - 1] + mid, rf"\smash{{{s}}}\vphantom{{X}}", color=el.word_colour(s))
        c.text((x + w / 2, 0.25), rf"\strut {n} signs, {len(atoms)} atoms", color="mutedtext")
    assert len(drawn(LINE)[0]) == 14 and len(drawn(LINE)[1]) == 15
