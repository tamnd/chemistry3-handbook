"""O2, Chapter 14, fig:ser-hole. Two N-H groups of the enzyme hold the oxygen atom of the acyl group."""

from _o2_14 import CENTRE, ENZYME, IN, RICH, general, mark, math, np, page, smooth, tint, words

from chb.figlib import FULL, figure
from chb.figlib.tikz import FILL

H = 2.75


def hole(c, x, y, strong):
    """Two N-H groups that point at the place (x, y) from the left and the right above, in a hollow of the enzyme."""
    p = np.array([(-3.1, 0.9), (-2.2, 0.55), (-1.3, 0.75), (-0.75, 1.55), (0, 1.85), (0.75, 1.55), (1.3, 0.75), (2.2, 0.55), (3.1, 0.9)]) * (1, 1.05) + (x, y + 0.45)
    top = y + 3.55
    edge = smooth(p)
    c.polygon([*edge, (p[-1][0], top), (p[0][0], top)], fill=tint(ENZYME, 0.87), color=None, layer=FILL)
    c.path(edge, color=ENZYME, width=1.2)
    for side, name in ((-1, "193"), (1, "195")):
        u = np.array([side * math.cos(math.radians(38)), math.sin(math.radians(38))])
        h, n = np.array([x, y]) + 1.35 * u, np.array([x, y]) + 2.15 * u
        words(c, *h, "H", IN)
        words(c, *n, "N", IN)
        c.path([h + 0.2 * u, n - 0.2 * u], color="ink", width=1.1)
        for turn in (52, -58):
            t = math.radians((38 if side > 0 else 142) + turn)
            v = np.array([math.cos(t), math.sin(t)])
            c.path([n + 0.2 * v, n + 0.72 * v], color="ink", width=1.1)
        c.path([np.array([x, y]) + (0.52 if strong and side > 0 else 0.27) * u, h - 0.2 * u], color="accent", width=2.0 if strong else 0.9, dash="dashed")
        words(c, x + side * 2.55, y + 2.95, name, ENZYME)


@figure("o2-14-hole-for-the-minus", size=(FULL, H), aspect="auto", kind="drawing",
        alt="Two pictures. In both a violet wall with a hollow stands over an oxygen atom, and the N-H groups of the units 193 and 195 point at it with dashed lines. Left: the oxygen atom of "
            "a flat C=O group, held by two thin lines. Right: the middle with four single bonds and O minus, held by two thick lines.")
def two_holes(c):
    page(c, FULL, H)
    for x, strong in ((3.4, False), (10.05, True)):
        y = 3.25
        hole(c, x, y, strong)
        if strong:
            _, at = general(c, "[CH3:1][C:2]([O-:3])([NH:4][CH3:5])[O:6][CH3:7]", {1: (-1, 0), 2: (0, 0), 3: (0, 1), 4: (1, 0), 5: (1.5, 0.866), 6: (0, -1), 7: (0.866, -1.5)},
                            x, y, names={1: "R", 5: "R'", 7: "serine"}, colours={3: RICH, 6: IN, 7: ENZYME}, bond=0.85, anchor=3)
        else:
            _, at = general(c, "[CH3:1][C:2](=[O:3])[NH:4][CH3:5]", {1: (-0.866, -0.5), 2: (0, 0), 3: (0, 1), 4: (0.866, -0.5), 5: (1.732, 0)},
                            x, y, names={1: "R", 5: "R'"}, bond=0.85, anchor=3)
        mark(c, at(2), CENTRE, k=0.6)
    words(c, 3.4, 0.35, "before act 1: held a little")
    words(c, 10.05, 0.35, "the middle: held well", "accent")
