"""F3, Chapter 8, fig:two-what-a-pair-removes. The square of the scatter, split into the patients and all the rest."""

import math

from _f3_08 import DRUG_1, DRUG_2, GAP, OTHER, SLEEP, deviation, tint

from chb.figlib import WIDE, figure
from chb.figlib import physics as ph

REST = deviation(SLEEP) ** 2 / 2
LIST = (deviation(DRUG_1) ** 2 + deviation(DRUG_2) ** 2) / 2
PEOPLE = LIST - REST
assert (f"{2 * REST:.1f}", f"{REST:.1f}", f"{LIST:.1f}", f"{PEOPLE:.1f}") == ("1.5", "0.8", "3.6", "2.8")
assert (f"{math.sqrt(REST):.2f}", f"{math.sqrt(PEOPLE):.1f}") == ("0.87", "1.7")


@figure("f3-08-what-a-pair-removes", size=(WIDE, 1.45), aspect="auto", kind="graph",
        alt="Two bars. The bar for one list has a long part of 2.8 for the patients and a short part of 0.8 for the rest. The bar "
            "for the differences has two short parts of 0.8 and nothing for the patients.")
def what_a_pair_removes(c):
    f = ph.Frame(c, (-1.35, 3.75), (0, 3))

    def bar(y, a, b, colour, words):
        c.polygon([f(a, y - 0.4), f(b, y - 0.4), f(b, y + 0.4), f(a, y + 0.4)], fill=tint(colour, 0.82), color=colour, width=0.8)
        c.text(f((a + b) / 2, y), words, pos="center", color=colour, size="footnotesize")

    c.text(f(-0.08, 2.2), "one list", pos="left")
    bar(2.2, 0, PEOPLE, OTHER, "patients 2.8")
    bar(2.2, PEOPLE, LIST, GAP, "rest 0.8")
    c.text(f(-0.08, 0.8), "the differences", pos="left")
    bar(0.8, 0, REST, GAP, "rest 0.8")
    bar(0.8, REST, 2 * REST, GAP, "rest 0.8")
    c.path([f(0, 0.1), f(0, 2.9)], width=0.8)
