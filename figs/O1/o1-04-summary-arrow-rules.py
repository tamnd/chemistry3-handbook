"""O1, Chapter 4, fig:psh-summary. Five questions for one step, with the answers for one example."""

from _o1_04 import page, state, step, words
from _o1_ideas import INKS, box, link

from chb.figlib import FULL, figure

H = 3.5


@figure("o1-04-summary-arrow-rules", size=(FULL, H), aspect="auto", kind="map",
        alt="Five boxes under one another with questions, and beside each the answer for a hydroxide ion and "
            "chloromethane. 1, which pair is rich: a lone pair of oxygen. 2, which place is poor: the carbon atom "
            "beside chlorine. 3, is there room, or what must leave: no room, so the pair of the line between "
            "carbon and chlorine leaves. 4, what do the arrows make: a line from oxygen to carbon, and a chloride "
            "ion. 5, does the account agree: 22 electrons and the charge minus 1 on both sides.")
def summary_arrow_rules(c):
    page(c, FULL, H)
    state(c, step("hydroxide-and-chloromethane"), 1, 6.9, 7.9, bond=1.0, letters="all")
    rows = (("Which pair is rich?", "a lone pair of the oxygen atom"),
            ("Which place is poor?", "the carbon atom beside chlorine"),
            ("Is there room, or what leaves?", "no room: the pair of C-Cl leaves"),
            ("What do the arrows make?", "a new line O-C, and a chloride ion"),
            ("Does the account agree?", "22 electrons and the charge $-1$, twice"))
    last = None
    for k, (ask, say) in enumerate(rows):
        y = 6.3 - 1.35 * k
        b = box(c, 3.2, y, 5.5, 0.8, ask, INKS[k])
        words(c, 0.1, y, f"{k + 1}", INKS[k], "right")
        words(c, 6.4, y, say, pos="right")
        if last:
            link(c, last, b)
        last = b
