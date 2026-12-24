"""O2, Chapter 5, fig:acy-polyester. A drink bottle and a piece of its chain with one ester link marked."""

from _o2_05 import bottle, dots, general, page, words, zig

from chb.figlib import BACK, FULL, figure

H = 2.85
CHAIN = ["O", "CO", "P", "CO", "O", "C", "C", "O", "CO"]


@figure("o2-05-one-link-of-polyester", size=(FULL, H), aspect="auto", kind="structure",
        alt="Left, a drink bottle. A thin line leads from its wall to a piece of the chain: an oxygen atom, a C=O, a benzene ring, a second C=O, an oxygen atom, two CH2 groups, an "
            "oxygen atom and the next C=O. The bond between the second C=O and its oxygen atom is marked as the link. The unit with the ring and the unit with two carbon "
            "atoms have braces. Dots on both sides.")
def polyester(c):
    page(c, FULL, H)
    bottle(c, 1.25, 0.8, 5.6)
    smiles, xy, groups = zig(["C", *CHAIN, "C"])
    ends = (groups[0][0], groups[-1][0])
    _, at = general(c, smiles, xy, 3.2, 4.75, {e: "" for e in ends}, bond=0.84, anchor=ends[0])
    dots(c, at(ends[0]), -1)
    dots(c, at(ends[1]), 1)
    a, n = at(groups[4][0]), at(groups[5][0])
    top = max(a[1], n[1])
    c.circle(((a[0] + n[0]) / 2, (a[1] + n[1]) / 2 + (0.25 if at(groups[4][1])[1] > a[1] else -0.35)), 1.12, n=60, fill="#FDE9D3", color="#B45309", width=1.0, dash="dashed", layer=BACK)
    words(c, (a[0] + n[0]) / 2, top + 1.75, "one link", "#B45309")
    c.path([(1.75, 4.6), (2.75, 4.75)], color="muted", width=0.7)
    for lo, hi, t in ((groups[2][0], groups[4][0], "the unit with the ring"), (groups[5][0], groups[8][0], "two carbon atoms")):
        c.brace((at(hi)[0] + 0.12, 1.3), (at(lo)[0] - 0.12, 1.3), color="ink")
        words(c, (at(lo)[0] + at(hi)[0]) / 2, 0.68, t)
