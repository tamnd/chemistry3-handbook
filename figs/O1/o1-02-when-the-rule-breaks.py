"""O1, Chapter 2, fig:drw-rule-breaks. Two places where a family does not climb in even steps: its first members, and its melting points."""

import itertools

from _o1_02 import FAMILY, STRUT, Graph, boiling, page, table_of
from chb.figlib import FULL, figure

H = 2.75
B = boiling()
OH = {0: 100.0, **B["alcohol"]}                       # water: the alcohol without a carbon atom
MELT = {int(r["carbons"]): float(r["kelvin"]) - 273.15 for r in table_of("data/O1/families-nist/extract/melting.csv") if r["family"] == "alkane"}


def back(v, n):
    """The number of the member n, foretold from the next two with the same step."""
    return 2 * v[n + 1] - v[n + 2]


@figure("o1-02-when-the-rule-breaks", size=(FULL, H), aspect="auto", kind="graph",
        alt="Left, boiling points of small alkanes and alcohols with open circles for foretold values. Methane is 27 degrees lower than foretold and "
            "water, as an alcohol without carbon, is 49 degrees higher. Right, melting points of alkanes from 5 to 12 carbon atoms climb in a "
            "zigzag: large and small steps in turn.")
def when_the_rule_breaks(c):
    page(c, FULL, H)
    g = Graph(c, 1.35, 1.1, 4.9, 5.1, (-0.4, 6.4), (-180, 170)).ticks(range(7), (-150, -100, -50, 0, 50, 100, 150), "carbon atoms", "boiling point in °C")
    for k, v in (("alkane", B["alkane"]), ("alcohol", OH)):
        first = min(v)
        g.line([(first, back(v, first)), (first + 1, v[first + 1])], FAMILY[k], 0.9, "dashed")
        g.line([(n, v[n]) for n in range(first + 1, 7)], FAMILY[k])
        g.dots([(n, v[n]) for n in range(first, 7)], FAMILY[k])
        g.dots([(first, back(v, first))], FAMILY[k], open_=True)
    assert round(back(OH, 0)) == 51 and round(back(B["alkane"], 1)) == -135
    c.text(g.at(0.25, 112), STRUT + "water", color=FAMILY["alcohol"], pos="right", gap=0)
    c.text(g.at(1.25, -160), STRUT + "methane", color=FAMILY["alkane"], pos="right", gap=0)
    m = Graph(c, 8.2, 1.1, 5.0, 5.1, (4.5, 12.5), (-140, 0)).ticks(range(5, 13), (-125, -100, -75, -50, -25, 0), "carbon atoms", "melting point in °C")
    m.line(sorted(MELT.items()), FAMILY["alkane"])
    m.dots([(n, t) for n, t in MELT.items() if n % 2 == 0], FAMILY["alkane"], 0.1)
    m.dots([(n, t) for n, t in MELT.items() if n % 2], FAMILY["alkane"], 0.1, open_=True)
    steps = [MELT[n + 1] - MELT[n] for n in range(5, 12)]
    assert all((a > b) == (k % 2 == 0) for k, (a, b) in enumerate(itertools.pairwise(steps))), steps
    c.circle(m.at(9.0, -118), 0.1, n=28, fill=FAMILY["alkane"], color=None)
    c.text(m.at(9.3, -118), STRUT + "even number", pos="right", gap=0, size="small")
    c.circle(m.at(9.0, -130), 0.1, n=28, fill="white", color=FAMILY["alkane"], width=1.0)
    c.text(m.at(9.3, -130), STRUT + "odd number", pos="right", gap=0, size="small")
