"""O2, Chapter 14, fig:ser-pocket. The hollow beside the place of work in three proteases, each with a side chain that fits."""

from _o2_14 import CENTRE, ENZYME, IN, NOTE, OUT, RICH, general, mark, np, page, smooth, tint, words

from chb.figlib import FULL, figure
from chb.figlib.tikz import FILL

H = 3.1
S = 0.62
WIDE = [(-2.05, 0), (-1.25, 0.03), (-0.98, -0.5), (-1.12, -1.4), (-0.85, -2.5), (0, -2.8), (0.85, -2.5), (1.12, -1.4), (0.98, -0.5), (1.25, 0.03), (2.05, 0)]
LONG = [(-2.05, 0), (-1.0, 0.03), (-0.72, -0.5), (-0.75, -1.7), (-0.7, -3.0), (0, -3.35), (0.7, -3.0), (0.75, -1.7), (0.72, -0.5), (1.0, 0.03), (2.05, 0)]
FLAT = [(-2.05, 0), (-1.05, 0.03), (-0.75, -0.35), (-0.62, -0.75), (-0.3, -1.0), (0, -1.05), (0.3, -1.0), (0.62, -0.75), (0.75, -0.35), (1.05, 0.03), (2.05, 0)]
CHAIN = "[CH3:1][NH:2][CH:3]({side})[C:4](=[O:5])[NH:6][CH3:7]"
BACK = {1: (-2.6, 0), 2: (-1.732, 0.5), 3: (-0.866, 0), 4: (0, 0.5), 5: (0, 1.5), 6: (0.866, 0), 7: (1.732, 0.5)}
RING = [(0, -1), (0, -2), (-0.866, -2.5), (-0.866, -3.5), (0, -4), (0.866, -3.5), (0.866, -2.5)]
KINDS = (("chymotrypsin", WIDE, "[CH2:11][C:12]1=[CH:13][CH:14]=[CH:15][CH:16]=[CH:17]1", RING, "wide and oily"),
         ("trypsin", LONG, "[CH2:11][CH2:12][CH2:13][CH2:14][NH3+:15]", [(0, -1), (0.5, -1.866), (0, -2.732), (0.5, -3.598), (0, -4.464)], "a minus at the bottom"),
         ("elastase", FLAT, "[CH3:11]", [(0, -1)], "almost filled up"))


@figure("o2-14-pocket-chooses", size=(FULL, H), aspect="auto", kind="drawing",
        alt="Three pictures of a chain that lies on a violet body with a hollow. In chymotrypsin the hollow is wide, and the ring of phenylalanine stands in it. In trypsin it is long, with "
            "a minus sign at the bottom, and the side chain of lysine with NH3 plus reaches down to it. In elastase the hollow is shallow and takes one methyl group. A dashed brown line "
            "marks the cut at the same place in all three.")
def pockets(c):
    page(c, FULL, H)
    for k, (name, form, side, spots, say) in enumerate(KINDS):
        x, y = 2.3 + 4.43 * k, 5.25
        edge = smooth(np.array(form) + (x, y))
        c.polygon([*edge, (x + 2.05, 0.75), (x - 2.05, 0.75)], fill=tint(ENZYME, 0.87), color=None, layer=FILL)
        c.path(edge, color=ENZYME, width=1.2)
        if k == 2:
            c.path(smooth(np.array(WIDE) + (x, y))[10:-10], color=ENZYME, width=0.8, dash="dashed")
        xy = BACK | {11 + j: (-0.866 + p[0], p[1]) for j, p in enumerate(spots)}
        _, at = general(c, CHAIN.format(side=side), xy, x, y + 0.72, names={1: "", 7: ""}, colours={15: IN} if k == 1 else {}, bond=S, anchor=3)
        mark(c, at(4), CENTRE, k=0.6, r=0.22)
        m = (at(4) + at(6)) / 2
        c.path([m + (-0.28, -0.42), m + (0.28, 0.42)], color=OUT, width=1.5, dash="dashed")
        words(c, m[0] + 0.62, m[1] + 0.62, "cut", OUT)
        if k == 1:
            words(c, x + 0.05, y - 3.62, r"$\ominus$", RICH)
        words(c, x, 1.08, say, NOTE)
        words(c, x, 0.4, name)
