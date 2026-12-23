"""O1, Chapter 9, fig:eli-answer-heavy. The two reacting shapes of P and of Q, and the alkene of each one."""

import _o1_09
from _o1_09 import circle, page, words

from chb.figlib import FULL, figure

_o1_09.LETTERS["D"], _o1_09.HUE["D"] = r"\mathrm{D}", "#B45309"

FOUR = (("P", ("H", "D", "CH3"), "H leaves", "\\emph{Z}, keeps D"), ("P", ("D", "CH3", "H"), "D leaves", "\\emph{E}, no D"),
        ("Q", ("H", "CH3", "D"), "H leaves", "\\emph{E}, keeps D"), ("Q", ("D", "H", "CH3"), "D leaves", "\\emph{Z}, no D"))


@figure("o1-09-answer-one-heavy-atom", size=(FULL, 2.05), kind="structure",
        alt="Four Newman circles with Br at the top and CH3 at the lower right in front. P with H at the bottom behind: Z, keeps D. P with D at the bottom: E, no D. Q with H at the bottom: E, keeps D. Q with D at "
            "the bottom: Z, no D.")
def answer_heavy(c):
    page(c, FULL, 2.05)
    for k, (name, back, gone, alkene) in enumerate(FOUR):
        x = 1.75 + 3.35 * k
        circle(c, (x, 3.1), ("Br", "CH3", "H"), back, 180, r=0.5, reach=1.08, gone=back[0])
        words(c, x - 1.35, 4.75, name)
        words(c, x, 1.05, gone)
        words(c, x, 0.5, alkene)
