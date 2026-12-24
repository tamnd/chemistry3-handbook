"""F7, Chapter 2, fig:knd-near. The sulfate ion in gypsum from the record COD 9013164: six distances, and the number of moves against the forgiven error."""

from _f7 import page

from chb.figlib import FULL, elements, figure

# distances between the oxygen atoms and largest errors of the 24 moves of a tetrahedron, computed from the places of the record
PAIRS = {(0, 1): 2.425, (2, 3): 2.435, (0, 3): 2.430, (1, 2): 2.430, (0, 2): 2.357, (1, 3): 2.357}
STEPS = [(0.0, 2), (0.0079, 8), (0.0788, 24)]


@figure("f7-02-near-is-not-exact", size=(FULL, 2.7), kind="graph",
        alt="Left: a sulfur atom with four oxygen atoms and six lines between them, with the lengths 2.425, 2.435, two times 2.430 and two times 2.357 angstroms. Right: a stair. For an error below 0.008 angstroms 2 moves fit, from 0.008 on 8 moves, and from 0.079 on all 24.")
def near(c):
    page(c, FULL, 2.7)
    # left: the four oxygen atoms as a tetrahedron, opened so that no two lines cover each other
    spot = {0: (3.0, 6.1), 1: (0.75, 1.75), 2: (3.55, 1.0), 3: (5.5, 2.5)}
    place = {(0, 1): (1.35, 4.2), (2, 3): (4.95, 1.4), (0, 3): (4.85, 4.5), (1, 2): (2.0, 0.95), (0, 2): (3.75, 3.95), (1, 3): (1.95, 2.5)}
    for (a, b), d in PAIRS.items():
        c.segment(spot[a], spot[b], color="ink" if d > 2.4 else "accent", width=1.2 if d > 2.4 else 1.8, dash="dashed" if (a, b) == (1, 3) else "solid")
        c.label(place[a, b], f"{d:.3f}", pos="center", color="ink" if d > 2.4 else "accent", tick=True)
    for p in spot.values():
        elements.atom(c, p, "O", 0.33)
    c.text((5.35, 6.2), "in Å", size="footnotesize")
    c.segment((6.5, 0.2), (6.5, 6.6), color="light", width=0.7)
    # right: the stair
    x0, y0, w, h = 7.75, 1.35, 5.2, 4.7

    def at(e, n):
        return x0 + w * e / 0.1, y0 + h * n / 26

    c.arrow((x0, y0), (x0 + w + 0.25, y0), width=1.0)
    c.arrow((x0, y0), (x0, y0 + h + 0.3), width=1.0)
    for e in (0, 0.02, 0.04, 0.06, 0.08, 0.1):
        p = at(e, 0)
        c.segment(p, (p[0], p[1] - 0.1), width=0.9)
        c.label((p[0], p[1] - 0.35), f"{e:g}", pos="center", tick=True)
    for n in (2, 8, 24):
        p = at(0, n)
        c.segment(p, (p[0] - 0.1, p[1]), width=0.9)
        c.label((p[0] - 0.35, p[1]), str(n), pos="center", tick=True)
    ends = [e for e, _ in STEPS[1:]] + [0.1]
    pts = [q for (e, n), stop in zip(STEPS, ends, strict=True) for q in (at(e, n), at(stop, n))]
    c.path(pts, color="accent", width=2.0)
    c.text((x0 + w / 2, 0.4), "error that you forgive, in Å", size="footnotesize")
    c.text((x0 + 0.2, y0 + h + 0.25), "moves that fit", pos="right", gap=0, size="footnotesize")
