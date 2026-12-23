"""O1, Chapter 2, fig:drw-lab-family. The data lab: two families with one covered point, and lines from the neighbours to it."""

from _o1_02 import FAMILY, STRUT, Graph, boiling, page
from chb.figlib import FULL, figure

H = 2.6
B = boiling()


@figure("o1-02-lab-one-family", size=(FULL, H), aspect="auto", kind="graph",
        alt="Boiling points of alkanes and alcohols with 5 to 12 carbon atoms. The alcohol with 9 carbon atoms is covered by a grey card with a "
            "question mark. Alcohols lie above alkanes, and the distance becomes smaller to the right.")
def lab_one_family(c):
    page(c, FULL, H)
    g = Graph(c, 1.6, 1.1, 8.6, 4.8, (4.5, 12.5), (0, 250)).ticks(range(5, 13), (0, 50, 100, 150, 200, 250), "carbon atoms in the chain", "boiling point in °C")
    for k in ("alkane", "alcohol"):
        g.dots([(n, t) for n, t in B[k].items() if n >= 5 and not (k == "alcohol" and n == 9)], FAMILY[k], 0.1)
    x, y = g.at(9, 212)
    c.polygon([(x - 0.32, y - 0.6), (x + 0.32, y - 0.6), (x + 0.32, y + 0.6), (x - 0.32, y + 0.6)], fill="#CBD5E1", color="#475569", width=0.8)
    c.text((x, y), STRUT + r"\textbf{?}")
    for t, k, name in ((4.2, "alcohol", "alcohols"), (2.6, "alkane", "alkanes")):
        c.circle((10.9, t), 0.1, n=28, fill=FAMILY[k], color=None)
        c.text((11.15, t), STRUT + name, color=FAMILY[k], pos="right", gap=0)
