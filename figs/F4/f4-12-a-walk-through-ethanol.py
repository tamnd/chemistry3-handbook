"""F4, Chapter 12, fig:smi-walk. The walk through ethanol, from the end carbon to the oxygen, and the line that it writes."""

from _f4_12 import MARK, graph, line, molecules, page, skeleton, trail, write

from chb.figlib import WIDE, figure

ETHANOL = molecules.structure("structures/ethanol.yaml")
LINE = write(ETHANOL, [1, 2, 3])
assert "".join(t.text for t in LINE) == "CCO"


@figure("f4-12-a-walk-through-ethanol", size=(WIDE, 1.75), aspect="auto", kind="drawing",
        alt="Left: the skeletal formula of ethanol. Middle: its three atoms as discs C, C and O with the numbers 1, 2 and 3, and an arrow beside "
            "each bond that shows the way from the first to the last. Right: the line C, C, O with the same numbers under the letters.")
def a_walk_through_ethanol(c):
    page(c, WIDE, 1.75)
    skeleton(c, ETHANOL, (1.5, 2.9), bond=0.85)
    g = graph(c, ETHANOL, (5.0, 2.9), bond=1.25, r=0.27)
    trail(c, g, LINE, mol=ETHANOL)
    c.arrow((7.05, 2.8), (7.75, 2.8), color="muted", width=1.6)
    at = line(c, 8.3, 2.8, LINE, pitch=0.5, size="Large")
    for k, x in enumerate(at):
        c.text((x, 2.2), str(k + 1), color=MARK, size="footnotesize")
    for x, w in ((1.5, "skeleton"), (5.0, "walk"), (9.05, "line")):
        c.text((x, 0.4), rf"\strut {w}", color="mutedtext")
