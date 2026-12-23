"""O1, Chapter 2, fig:drw-solid. The melting points of acids with 18 carbon atoms against the number of double bonds."""

from _o1_02 import STRUT, Graph, page
from chb.figlib import FULL, figure

H = 2.75
CIS = ((0, 69.3, "stearic"), (1, 16.3, "oleic"), (2, -6.8, "linoleic"), (3, -16.5, "linolenic"))     # °C, data/O1/families-nist and PubChem
TRANS = (1, 43.8, "elaidic, trans")
COLD, WARM = 4, 20


@figure("o1-02-solid-against-double-bonds", size=(FULL, H), aspect="auto", kind="graph",
        alt="Melting point against the number of double bonds. Without a double bond 69 degrees, with one cis double bond 16, with two minus 7, "
            "with three minus 17. The trans form with one double bond melts at 44 degrees. Two lines show a room at 20 and a refrigerator at 4 degrees.")
def solid_against(c):
    page(c, FULL, H)
    g = Graph(c, 1.5, 1.1, 9.0, 5.2, (-0.4, 3.4), (-30, 80)).ticks((0, 1, 2, 3), (-20, 0, 20, 40, 60, 80), "double bonds in the chain", "melting point in °C", grid=False)
    for t, words in ((WARM, "a room, 20 °C"), (COLD, "a refrigerator, 4 °C")):
        c.segment(g.at(-0.4, t), g.at(3.4, t), color="muted", width=0.8, dash="dashed")
        c.text((g.at(3.4, t)[0] + 0.08, g.at(0, t)[1]), STRUT + words, pos="right", gap=0, color="mutedtext", size="small")
    g.line([p[:2] for p in CIS], "#B45309")
    g.dots([p[:2] for p in CIS], "#B45309", 0.11)
    for n, t, name in CIS:
        c.text(g.at(n + 0.07, t + (11 if name == "oleic" else 3)), STRUT + name, pos="right", gap=0)
    g.dots([TRANS[:2]], "#0F6868", 0.11)
    c.text(g.at(1.07, TRANS[1] + 3), STRUT + r"elaidic, \textit{trans}", pos="right", gap=0, color="#0F6868")
