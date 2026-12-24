"""B1, Chapter 12, fig:dna-dna-or-rna. Four units from the middle of a chain, with two sugars and three bases."""

from _b1 import page
from _b1_12 import GREY, base, heading, hung, sugar
from chb.figlib import FULL, figure

H = 3.55
UNITS = (("A", "H", "T"), ("B", "OH", "A"), ("C", "H", "U"), ("D", "OH", "U"))


@figure("b1-12-check-dna-or-rna", size=(FULL, H), kind="structure",
        alt="Four units, each a ring of the sugar with a base. A has H at carbon 2 prime and a ring of six atoms with a CH3 group. B has OH at carbon 2 prime and a base of two rings with NH2. C has H at carbon 2 prime and a ring of six atoms with two oxygen atoms and no CH3 group. D has OH at carbon 2 prime and the same base as C.")
def f(c):
    page(c, FULL, H)
    c.segment((6.73, 0.3), (6.73, 8.7), color="light", width=0.8)
    c.segment((0.2, 4.4), (13.26, 4.4), color="light", width=0.8)
    for k, (name, two, letter) in enumerate(UNITS):
        x, y = 2.25 + 6.75 * (k % 2), 6.05 - 4.4 * (k // 2)
        heading(c, x - 1.9, y + 2.1, name)
        s = sugar(c, x, y, 0.95, two=two, three="O", colour=GREY, hot=False)
        low = s["lowC3"]
        c.segment(low - (0, 0.18), low - (0, 0.5), color=GREY, width=0.9, dash="dashed")
        c.segment(s["C5"], s["C5"] - (0.45, -0.25), color=GREY, width=0.9, dash="dashed")
        base(c, letter, hung(letter, s["C1"], 42, 0.58), room=0.16)
