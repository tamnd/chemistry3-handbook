"""I2, Chapter 3, fig:cis-sheet. The nets of an octahedron and of a prism, and a hexagon, with numbered corners."""

import math

from _i2_03 import BACK, ACROSS, page, tint

from chb.figlib import FULL, figure

E = 1.36
H = E * math.sqrt(3) / 2


def net(c, x, y, corners, faces, title, tx):
    """Full lines are cut, broken lines are folded. corners: name -> (place, number)."""
    count = {}
    for face in faces:
        c.polygon([(x + corners[k][0][0], y + corners[k][0][1]) for k in face], fill=tint("#0F766E", 0.9), color=None, layer=BACK)
        for p, q in zip(face, face[1:] + face[:1], strict=True):
            count[frozenset((p, q))] = count.get(frozenset((p, q)), 0) + 1
    for edge, n in count.items():
        p, q = (corners[k][0] for k in sorted(edge))
        c.segment((x + p[0], y + p[1]), (x + q[0], y + q[1]), color="ink" if n == 1 else "mutedtext", width=1.5 if n == 1 else 1.2,
                  dash="solid" if n == 1 else "dashed")
    for (px, py), k in corners.values():
        c.circle((x + px, y + py), 0.21, fill="white", color="#475569", width=0.9)
        c.text((x + px, y + py), rf"\strut {k}", gap=0, size="footnotesize")
    c.text((tx, 0.7), r"\strut " + title, gap=0)


@figure("i2-03-sheet-of-shapes", size=(FULL, 2.6), aspect="auto", kind="drawing",
        alt="Three outlines to cut out. A net of eight triangles for the octahedron, a net of three squares and two triangles for the prism, and a flat hexagon. The "
            "corners have the numbers 1 to 6, and in the nets some numbers come more than once. Full lines are cut and broken lines are folded.")
def sheet_of_shapes(c):
    page(c, FULL, 2.6)
    t = {f"t{k}": ((E * (k + 0.5), H), n) for k, n in enumerate((1, 3, 4, 1))}
    b = {f"b{k}": ((E * k, 0.0), n) for k, n in enumerate((5, 6, 2, 5))}
    octa = {**t, **b, "up": ((E, 2 * H), 4), "down": ((1.5 * E, -H), 5)}
    faces = [("b0", "b1", "t0"), ("t0", "b1", "t1"), ("b1", "b2", "t1"), ("t1", "b2", "t2"), ("b2", "b3", "t2"), ("t2", "b3", "t3"),
             ("t0", "t1", "up"), ("b1", "b2", "down")]
    met = [frozenset(octa[k][1] for k in face) for face in faces]
    assert len(set(met)) == 8 and all(ACROSS[i - 1] + 1 not in m for m in met for i in m)
    net(c, 0.4, 2.45 + 0.35, octa, faces, "octahedron", 2.7)
    low = {f"l{k}": ((E * k, 0.0), n) for k, n in enumerate((4, 5, 6, 4))}
    high = {f"h{k}": ((E * k, E), n) for k, n in enumerate((1, 2, 3, 1))}
    prism = {**low, **high, "up": ((1.5 * E, E + H), 1), "down": ((1.5 * E, -H), 4)}
    net(c, 5.75, 2.8 + 0.1, prism, [("l0", "l1", "h1", "h0"), ("l1", "l2", "h2", "h1"), ("l2", "l3", "h3", "h2"), ("h1", "h2", "up"), ("l1", "l2", "down")],
        "prism", 5.75 + 1.5 * E)
    six = {f"c{k}": ((E * math.sin(k * math.pi / 3), E * math.cos(k * math.pi / 3)), k + 1) for k in range(6)}
    net(c, 11.75, 3.6, six, [tuple(six)], "hexagon", 11.75)
    c.segment((2.3, 0.2), (3.2, 0.2), color="ink", width=1.5)
    c.text((3.35, 0.2), r"\strut cut", pos="right", gap=0, color="mutedtext")
    c.segment((7.3, 0.2), (8.2, 0.2), color="mutedtext", width=1.0, dash="dashed")
    c.text((8.35, 0.2), r"\strut fold", pos="right", gap=0, color="mutedtext")
