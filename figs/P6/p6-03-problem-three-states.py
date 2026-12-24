"""P6, Chapter 3, fig:prt-problem-three. A molecule with three states."""

from _p6_03 import ENERGY, FULL, page, words

from chb.figlib import figure


@figure("p6-03-problem-three-states", size=(FULL, 2.1), kind="drawing",
        alt="A ladder with three single states at 0, 1.0 and 2.5 kJ/mol, beside an arrow for the energy.")
def f(c):
    page(c, FULL, 2.1)
    c.arrow((4.2, 0.7), (4.2, 4.95), color=ENERGY, width=1.0)
    words(c, 4.0, 4.6, "energy / (kJ/mol)", pos="left", color=ENERGY)
    for e, s in ((0, "0"), (1, "1.0"), (2.5, "2.5")):
        c.segment((5.0, 0.9 + 1.4 * e), (7.6, 0.9 + 1.4 * e), width=1.3)
        words(c, 7.8, 0.9 + 1.4 * e, s, pos="right")
