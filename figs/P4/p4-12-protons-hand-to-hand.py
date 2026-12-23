"""P4, Chapter 12, fig:cro-protons. A chain of water with one proton too many at the left, and after each proton moved over.
The positions are those of interactive/protons-hand-to-hand: angles of a tetrahedron, 0.276 nm from O to O, 0.096 nm for O-H."""

from _p4_12 import FULL, HIDDEN, math, np, page

from chb.figlib import figure, models

OO, OH, N = 2.76, 0.96, 5
HALF = math.radians(109.47 / 2)
RED, WHITE = "#C30503", "#F8FAFC"


def chain(handed):
    """The atoms (element, place, marked) and the bonds when the first `handed` protons have moved over."""
    o = [np.array([OO * math.sin(HALF) * i, OO * math.cos(HALF) / 2 * (-1) ** i, 0.0]) for i in range(N)]
    atoms, bonds, links = [("O", p, False) for p in o], [], []

    def h(i, d, marked=False, long=OH):
        q = o[i] + long * d / np.linalg.norm(d)
        atoms.append(("H", q, marked))
        bonds.append((o[i], q))

    for i in range(N):
        out = np.array([0, math.cos(HALF) * (-1) ** i, 0])
        side = np.array([0, 0, math.sin(HALF)])
        h(i, out + side * (-1) ** i)
        if i == 0:
            h(0, out - side)
        if i == N - 1:
            h(i, np.array([math.sin(HALF), -math.cos(HALF) * (-1) ** i, 0]))
        else:
            d = o[i + 1] - o[i]
            if i < handed:
                h(i + 1, -d, True)
                links.append((o[i], o[i + 1] - OH * d / OO))
            else:
                h(i, d, True)
                links.append((o[i] + OH * d / OO, o[i + 1]))
    return atoms, bonds, links


def paint(c, at, scale, handed, turn=16, tilt=20):
    atoms, bonds, links = chain(handed)
    mid = np.array([OO * math.sin(HALF) * (N - 1) / 2, 0, 0])
    see = lambda p: models.view(np.asarray(p) - mid, turn, tilt)  # noqa: E731
    put = lambda p: (at[0] + scale * see(p)[0], at[1] + scale * see(p)[1])  # noqa: E731
    parts = []
    for p, q in links:
        u, v = p + 0.16 * (q - p), p + 0.78 * (q - p)
        parts.append((see((p + q) / 2)[2], lambda u=u, v=v: c.segment(put(u), put(v), color=HIDDEN, width=1.2, dash="dashed")))
    for p, q in bonds:
        parts.append((see((p + q) / 2)[2] - 0.01, lambda p=p, q=q: c.segment(put(p), put(q), color="ink", width=2.6)))
    for who, p, marked in atoms:
        r, fill = (0.4, RED) if who == "O" else (0.27, HIDDEN if marked else WHITE)
        parts.append((see(p)[2] + 0.02, lambda p=p, r=r, fill=fill: c.circle(put(p), r * scale, fill=fill, color="ink", width=0.7)))
    for _, f in sorted(parts, key=lambda s: s[0]):
        f()
    return put, atoms


@figure("p4-12-protons-hand-to-hand", size=(FULL, 3.0), kind="molecule-3d",
        alt="Two pictures of the same chain of five water molecules, joined by dashed hydrogen bonds. In the upper one the first oxygen atom at the left "
            "carries three hydrogen atoms and a plus sign. Four hydrogen atoms in the bonds are violet. In the lower one each violet atom sits on the "
            "next oxygen atom, and the last molecule at the right carries three hydrogen atoms and the plus sign. The oxygen atoms have not moved.")
def protons(c):
    page(c, FULL, 3.0)
    for y, handed, words in ((5.4, 0, "before"), (1.8, N - 1, "after")):
        c.text((0.1, y + 1.75), words, pos="right", gap=0)
        put, atoms = paint(c, (6.6, y), 1.06, handed)
        assert sum(a[0] == "H" for a in atoms) == 2 * N + 1
        end = atoms[0][1] if handed == 0 else atoms[N - 1][1]
        x, v = put(end)
        c.label((x - 0.95 if handed == 0 else x + 1.35, v + (0.35 if handed else -0.55)), "+", pos="center", size="Large", color="#BE123C")
    c.arrow((4.75, 3.85), (4.75, 3.35), color=HIDDEN, width=1.4)
    c.text((5.0, 3.6), "each violet proton moves over once", pos="right", gap=0, color=HIDDEN)
