"""F4, Chapter 6, fig:dep-menthol. The two chairs of menthol: all three groups outward, and all three upright."""

from _f4_06 import draw_chair, page, sides

from chb.figlib import FULL, figure

RING = (6, 5, 4, 3, 2, 7)
NAMES = {8: "OH", 9: "CH(CH3)2", 1: "CH3", None: "H"}
WAYS = {k: {w: NAMES[n] for w, n in two.items()} for k, two in enumerate(sides("structures/menthol-1r2s5r.yaml", RING))
        if any(two.values())}


@figure("f4-06-menthol-in-the-chair", size=(FULL, 2.05), aspect="auto", kind="structure",
        alt="The two chairs of menthol, C10H20O. In the first, OH, methyl and propan-2-yl all point outward, and the hydrogens "
            "beside them are upright. In the second, after the flip, all three groups are upright and crowd.")
def menthol_in_the_chair(c):
    page(c, FULL, 2.05, low=0.0)
    out = 0 if "OH" == WAYS[0]["down"] else 1
    for x, high, words in ((3.0, out, "all three outward"), (10.0, 1 - out, "all three upright")):
        draw_chair(c, (x, 2.8), WAYS, size=1.35, high=high, line=1.1)
        c.text((x, 0.4), words, color="mutedtext")
