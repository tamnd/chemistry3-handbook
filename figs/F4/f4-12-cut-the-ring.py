"""F4, Chapter 12, fig:smi-cut. Cyclohexane, one bond of it cut, and the line with a number at both ends of the cut."""

from _f4_12 import COUNT, MARK, graph, line, molecules, page, skeleton, text, trail, write

from chb.figlib import FULL, figure

RING = molecules.structure("structures/cyclohexane.yaml")
LINE = write(RING, [1, 2, 3, 4, 5, 6], cuts=[(6, 1)])
assert text(LINE) == "C1CCCCC1"


@figure("f4-12-cut-the-ring", size=(FULL, 1.9), aspect="auto", kind="drawing",
        alt="Three pictures. The skeleton of cyclohexane, a hexagon. The ring as six carbons with one bond cut, and both ends of the cut have the "
            "digit 1, while five arrows lead round the ring from the first carbon to the sixth. The line C 1 C C C C C 1, with an arc that joins "
            "its two digits.")
def cut_the_ring(c):
    page(c, FULL, 1.9)
    skeleton(c, RING, (1.35, 2.75), bond=1.0)
    c.text((1.35, 0.4), r"\strut the ring", color="mutedtext")
    c.arrow((2.8, 2.75), (3.5, 2.75), color="#64748B", width=1.6)
    g = graph(c, RING, (5.75, 2.75), bond=1.2, r=0.24, cuts=[(6, 1)])
    trail(c, g, LINE, off=0.2, numbers=False)
    mid = [(g.atom(1)[i] + g.atom(6)[i]) / 2 for i in (0, 1)]
    centre = [sum(p[i] for p in g.at) / 6 for i in (0, 1)]
    out = [mid[i] - centre[i] for i in (0, 1)]
    for a in (1, 6):
        p = [0.62 * mid[i] + 0.38 * g.atom(a)[i] + 0.3 * out[i] for i in (0, 1)]
        c.text(p, "1", color=COUNT)
    c.text((5.75, 0.4), r"\strut one bond is cut", color="mutedtext")
    c.arrow((7.95, 2.75), (8.65, 2.75), color="#64748B", width=1.6)
    at = line(c, 11.1, 2.6, LINE, pitch=0.4, size="Large", centre=True)
    c.path([(at[1], 2.95), (at[1], 3.6), (at[7], 3.6), (at[7], 2.95)], color=COUNT, width=1.1)
    c.text(((at[1] + at[7]) / 2, 3.85), r"\strut a bond", color=COUNT)
    c.text((11.1, 1.7), r"\strut start here, go round", color=MARK)
    c.text((11.1, 0.4), r"\strut the line", color="mutedtext")
