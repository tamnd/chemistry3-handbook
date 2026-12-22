"""F4, Chapter 4, fig:cpx-haem. The core of haem: four small rings with nitrogen, joined by four carbons, and iron(II)."""

import math

from _f4_tags import page

from chb.figlib import FULL, figure

IRON, BLUE = "#B45309", "#1D4ED8"
FE_N, RING = 2.01, ((0.0, 2.01), (1.09, 2.84), (0.68, 4.19), (-0.68, 4.19), (-1.09, 2.84))
MESO = (2.42, 2.42)


def core():
    """Places in angstroms, and the bonds, of 20 carbons and 4 nitrogens. The names are ring and number in the ring."""
    at, bonds = {}, []
    for q in range(4):
        a = -math.radians(90 * q)
        turn = lambda p, a=a: (p[0] * math.cos(a) - p[1] * math.sin(a), p[0] * math.sin(a) + p[1] * math.cos(a))
        for k, p in enumerate(RING):
            at[q, k] = turn(p)
            bonds.append(((q, k), (q, (k + 1) % 5)))
        at[q, 5] = turn(MESO)
        bonds += [((q, 1), (q, 5)), ((q, 5), ((q + 1) % 4, 4))]
    return at, bonds


def doubles(atoms, bonds):
    """Double bonds so that each atom has one: the first complete way that a search finds."""
    if not atoms:
        return []
    a = min(atoms)
    for b in bonds:
        if a in b and set(b) <= atoms:
            rest = doubles(atoms - set(b), bonds)
            if rest is not None:
                return [b, *rest]
    return None


@figure("f4-04-iron-in-blood", size=(FULL, 2.95), aspect="auto", kind="structure",
        alt="A flat molecule drawn with lines. Iron 2 plus is in the middle. Four nitrogens hold it from four sides. Each nitrogen is "
            "part of a ring of five atoms, and four carbons join the four rings to one large ring. Two of the nitrogens have a "
            "minus sign. Single and double bonds alternate round the large ring.")
def iron_in_blood(c):
    page(c, FULL, 2.95)
    at, bonds = core()
    minus = {(0, 0), (2, 0)}
    twice = doubles(set(at) - minus, bonds)
    assert len(twice) == 11 and len(bonds) == 28 and len(at) == 24
    s, x, y = 0.77, 4.1, 3.75
    spot = {k: (x + s * u, y + s * v) for k, (u, v) in at.items()}
    middle = {q: tuple(sum(at[q, k][i] for k in range(5)) / 5 for i in (0, 1)) for q in range(4)}
    for a, b in bonds:
        p, q = spot[a], spot[b]
        d = math.dist(p, q)
        u = ((q[0] - p[0]) / d, (q[1] - p[1]) / d)
        cut = [0.22 if k[1] == 0 else 0.0 for k in (a, b)]
        p, q = (p[0] + cut[0] * u[0], p[1] + cut[0] * u[1]), (q[0] - cut[1] * u[0], q[1] - cut[1] * u[1])
        c.segment(p, q, width=1.3)
        if (a, b) in twice:
            inside = middle[a[0]] if a[1] < 5 and b[1] < 5 else (0.0, 0.0)
            m = (x + s * inside[0], y + s * inside[1])
            n = (-u[1], u[0])
            if n[0] * (m[0] - p[0]) + n[1] * (m[1] - p[1]) < 0:
                n = (u[1], -u[0])
            e0, e1 = (0.03 if cut[0] else 0.12), (0.03 if cut[1] else 0.12)
            c.segment((p[0] + 0.1 * n[0] + e0 * u[0], p[1] + 0.1 * n[1] + e0 * u[1]),
                      (q[0] + 0.1 * n[0] - e1 * u[0], q[1] + 0.1 * n[1] - e1 * u[1]), width=1.3)
    for q in range(4):
        p = spot[q, 0]
        d = math.dist(p, (x, y))
        u = ((p[0] - x) / d, (p[1] - y) / d)
        c.segment((x + 0.42 * u[0], y + 0.42 * u[1]), (p[0] - 0.23 * u[0], p[1] - 0.23 * u[1]), color=IRON, width=1.6)
        c.label(p, r"\mathrm{N}", pos="center", color=BLUE)
        if (q, 0) in minus:
            c.label((p[0] + 0.24, p[1] + 0.17), "-", pos="center", color=BLUE, size="scriptsize")
    c.circle((x, y), 0.4, fill="#FBE7D3", color=IRON, width=1.0)
    c.label((x, y), r"\mathrm{Fe}^{2+}", pos="center", color=IRON, size="footnotesize", tick=True)
    for v, words in ((5.6, "Each corner is a carbon."), (4.55, "Four nitrogens of one ligand"), (4.05, "hold the iron."),
                     (3.0, "Haem has side groups at the"), (2.5, "outer corners, left out here.")):
        c.text((8.15, v), r"\strut " + words, pos="right", gap=0, color="mutedtext", size="footnotesize")
