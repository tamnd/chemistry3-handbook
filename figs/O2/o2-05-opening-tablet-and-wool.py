"""O2, Chapter 5, fig:acy-opening. A tablet bottle and a woollen jumper, with the C=O bond of each and its neighbour."""

from _o2_05 import FILL, IN, OUT, dots, general, page, shape, tablets, tint, words, zig

from chb.figlib import BACK, FULL, figure

H = 3.55
WOOL = ("#C7BFD9", "#6D5F92")


def jumper(c, x, y, k=1.0):
    """A woollen jumper with the middle of its hem at (x, y)."""
    half = [(0.0, 0.0), (0.78, 0.0), (0.8, 1.15), (1.3, 0.42), (1.68, 0.66), (1.05, 2.0), (0.45, 2.3), (0.22, 2.1), (0.0, 2.05)]
    out = [(x + k * a, y + k * b) for a, b in half] + [(x - k * a, y + k * b) for a, b in reversed(half[1:-1])]
    c.polygon(out, fill=WOOL[0], color=WOOL[1], width=1.1, layer=FILL)
    for a, b in (((-0.78, 0.17), (0.78, 0.17)), ((1.23, 0.53), (1.6, 0.77)), ((-1.23, 0.53), (-1.6, 0.77))):
        c.segment((x + k * a[0], y + k * a[1]), (x + k * b[0], y + k * b[1]), color=WOOL[1], width=0.8)
    for row in range(5):                                            # the stitches, as small V
        for col in range(-3, 4):
            u, v = x + k * 0.2 * col, y + k * (0.42 + 0.3 * row)
            c.path([(u - 0.06 * k, v + 0.08 * k), (u, v), (u + 0.06 * k, v + 0.08 * k)], color=WOOL[1], width=0.7)


@figure("o2-05-opening-tablet-and-wool", size=(FULL, H), aspect="auto", kind="drawing",
        alt="Above, an open bottle of tablets and the skeletal formula of aspirin: a circle marks the C=O whose neighbour is an oxygen atom, with a benzene ring behind it. Below, a woollen "
            "jumper and a piece of a protein chain with dots at both ends: a circle marks a C=O whose neighbour is a nitrogen atom. The two bonds are written out as C=O next to O and C=O "
            "next to N.")
def opening(c):
    page(c, FULL, H)
    tablets(c, 1.35, 5.7)
    words(c, 1.75, 5.3, "a bottle of aspirin", "muted")
    d = shape(c, "aspirin", 7.0, 6.9, bond=0.82)
    a, o = d.at[1], d.at[3]
    c.circle(((a[0] + o[0]) / 2, (a[1] + o[1]) / 2 + 0.05), 0.78, n=60, fill=tint(OUT, 0.8), color=OUT, width=1.1, dash="dashed", layer=BACK)
    words(c, 9.58, 7.3, "the neighbour is oxygen", OUT, "right")
    words(c, 9.58, 6.8, "behind it, a ring", "ink", "right")
    c.segment((0.2, 4.65), (13.2, 4.65), color="light", width=0.7)
    jumper(c, 1.95, 1.05, 1.05)
    words(c, 1.95, 0.6, "a woollen jumper", "muted")
    smiles, xy, groups = zig(["C", "N", "CM", "CO", "N", "C", "CO", "N", "C"])
    ends = (groups[0][0], groups[-1][0])
    _, at = general(c, smiles, xy, 4.45, 2.2, {e: "" for e in ends}, bond=0.76, anchor=ends[0])
    dots(c, at(ends[0]), -1)
    dots(c, at(ends[1]), 1)
    a, n = at(groups[3][0]), at(groups[4][0])
    c.circle(((a[0] + n[0]) / 2, (a[1] + n[1]) / 2 + 0.02), 0.74, n=60, fill=tint(IN, 0.85), color=IN, width=1.1, dash="dashed", layer=BACK)
    words(c, 10.35, 2.6, "the neighbour", IN, "right")
    words(c, 10.35, 2.15, "is nitrogen", IN, "right")
    words(c, 10.35, 1.6, "the chain goes on", "ink", "right")
