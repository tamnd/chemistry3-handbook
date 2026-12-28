"""T3, Chapter 9, fig:dlt-summary-three-gates-one-test. The whole chapter on one page: on the left, design, the three gates a harm
must pass, with one of them shut; on the right, judgement, a test that answers with finds and clears and never a verdict."""

from _t3 import GREY, RIGHT, WRONG, arrow, cross, page, says, words
from _t3_09 import ASK, bead
from chb.figlib import FILL, figure


@figure("t3-09-summary-three-gates-one-test", size=(5.3, 2.9), kind="drawing",
        alt="Two panels. On the left, headed design, a molecule meets three gates in a row named reach, uptake and act; the middle "
            "gate is shut, so the molecule cannot pass and no harm follows. On the right, headed judge, a test box takes molecules in "
            "and sorts them into finds and clears, with a note that it gives a rate of error, never a verdict.")
def summary(c):
    page(c, 5.3, 2.9)
    # divider
    c.segment((6.9, 0.8), (6.9, 6.6), color=GREY, width=0.8, dash="dashed")
    # --- left: design, three gates ---
    words(c, 3.3, 6.6, "design: three gates", colour="ink")
    y = 4.2
    bead(c, 0.7, y, r=0.14, colour="ink")
    names = ["reach", "uptake", "act"]
    gx = [2.0, 3.4, 4.8]
    for i, (x, nm) in enumerate(zip(gx, names)):
        shut = (i == 1)
        col = WRONG if shut else GREY
        c.segment((x, y + 0.9), (x, y + 0.3), color=col, width=1.6)
        c.segment((x, y - 0.3), (x, y - 0.9), color=col, width=1.6)
        if shut:
            c.segment((x, y + 0.3), (x, y - 0.3), color=WRONG, width=1.6)   # the gap is closed
        words(c, x, y - 1.4, nm, colour=col, size="small")
    arrow(c, [(1.0, y), (1.7, y)], colour=GREY)
    cross(c, 5.9, y, r=0.18)
    words(c, 5.9, y - 1.0, ["no harm", "follows"], colour="ink", size="small")
    words(c, 3.3, 1.2, "one gate shut is enough", colour="ink", size="small")
    # --- right: judge, one test ---
    words(c, 10.4, 6.6, "judge: one test", colour="ink")
    c.polygon([(8.4, 3.4), (10.0, 3.4), (10.0, 5.0), (8.4, 5.0)], fill="#FFFFFF", color=GREY, width=1.0, layer=FILL)
    words(c, 9.2, 4.2, "test", colour="ink", size="small")
    arrow(c, [(7.6, 4.2), (8.3, 4.2)], colour=GREY)
    arrow(c, [(10.1, 4.6), (10.9, 5.1)], colour=RIGHT)
    arrow(c, [(10.1, 3.8), (10.9, 3.3)], colour=ASK)
    words(c, 12.3, 5.1, "finds the harm", colour=RIGHT, size="small")
    words(c, 12.3, 3.3, "clears the safe", colour=ASK, size="small")
    words(c, 10.4, 1.6, ["a rate of error,", "never a verdict"], colour="ink", size="small")
    says(c, 13.2, 0.35, "our one-page map of the chapter")
