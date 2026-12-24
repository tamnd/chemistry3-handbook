"""B1, Chapter 4, fig:pep-check-read. The chain Phe-Gly-Ser-Asp at pH 7.4 with its amino end at the right."""

from _b1 import page
from _b1_04 import paper
from chb.figlib import FULL, figure


@figure("b1-04-check-read-sequence", size=(FULL, 2.75), kind="structure",
        alt="A chain of four residues on a zigzag line. The NH3+ is at the right end and the COO- at the left end. From the right to the left the side chains "
            "are: a CH2 with a ring of six carbons, a single H, a CH2 with an OH, and a CH2 with COO-.")
def draw(c):
    page(c, FULL, 2.75)
    p = paper(c, ["Phe", "", "Ser", "Asp"], 11.5, 2.65, b=1.0, up=False, left=True, side=0.62, flips=(3, 4), colour="ink")
    x, y = p[2, "A"]
    c.segment((x, y), (x, y - 0.5), color="ink", width=1.1)
    c.label((x, y - 0.68), r"\mathrm{H}", pos="center")
