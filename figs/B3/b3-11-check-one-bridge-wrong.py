"""B3, Chapter 11, fig:gtl-check-bridge. Four of the 15 ways to close three bridges between A6, A7, A11, A20, B7 and B19. Way 1 is insulin."""

from _b3 import PROTEIN, SULFUR, page, tint
from _b3_01 import panel, words
from chb.figlib import FULL, figure

CHAIN_A = "#1D4ED8"
WAYS = (("A6 A11", "A7 B7", "A20 B19"), ("A6 A7", "A11 A20", "B7 B19"), ("A6 A11", "A7 B19", "A20 B7"), ("A7 A11", "A6 B7", "A20 B19"))
for w in WAYS:
    assert sorted(" ".join(w).split()) == sorted(["A6", "A7", "A11", "A20", "B7", "B19"])


@figure("b3-11-check-one-bridge-wrong", size=(FULL, 2.9), aspect="auto", kind="structure",
        alt="Four drawings of chain A over chain B. 1: A6 to A11, A7 to B7, A20 to B19. 2: A6 to A7, A11 to A20, B7 to B19. 3: A6 to A11, A7 to B19, A20 to B7. 4: A7 to A11, A6 to B7, A20 to B19.")
def ways(c):
    page(c, FULL, 2.9)
    s = 0.183
    for k, way in enumerate(WAYS):
        x0, y0 = 0.1 + 6.7 * (k % 2), 3.75 - 3.65 * (k // 2)
        panel(c, x0, y0, x0 + 6.5, y0 + 3.5)
        words(c, x0 + 0.3, y0 + 3.15, str(k + 1))
        ya, yb = y0 + 2.2, y0 + 0.95
        def at(name):
            return x0 + 0.65 + s * int(name[1:]), ya if name[0] == "A" else yb
        for ink, y, n, t in ((CHAIN_A, ya, 21, "A"), (PROTEIN, yb, 30, "B")):
            c.segment((x0 + 0.65 + s, y), (x0 + 0.65 + s * n, y), color=ink, width=3.6)
            words(c, x0 + 0.42, y, t, colour=ink)
        for bond in way:
            p, q = (at(t) for t in bond.split())
            if p[1] != q[1]:
                c.segment(p, q, color=SULFUR, width=2.0)
            else:
                h = 0.5 if p[1] == ya else 0.42
                c.path([p, (p[0], p[1] + h), (q[0], q[1] + h), q], color=SULFUR, width=2.0)
        for name in ("A6", "A7", "A11", "A20", "B7", "B19"):
            p = at(name)
            c.circle(p, 0.1, fill=tint(SULFUR, 0.3), color="#7C5A00", width=0.7)
            if name[0] == "B":
                words(c, p[0], p[1] - 0.32, name[1:], colour="mutedtext")
            else:
                left = name == "A6"
                words(c, p[0] + (-0.22 if left else 0.24), p[1] + 0.26, name[1:], colour="mutedtext")
