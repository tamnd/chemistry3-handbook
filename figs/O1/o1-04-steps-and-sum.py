"""O1, Chapter 4, fig:psh-sum. Three steps, what cancels, and the sum."""

from _o1 import both
from _o1_04 import page, words

from chb.figlib import FULL, figure

H = 2.15
NAME = {"A": r"\mathrm{(CH_3)_3COH}", "AH": r"\mathrm{(CH_3)_3COH_2^+}", "C": r"\mathrm{(CH_3)_3C^+}", "E": r"\mathrm{(CH_3)_2C{=}CH_2}",
        "W": r"\mathrm{H_2O}", "H": r"\mathrm{H_3O^+}"}
# the particles of each step, and 1 for those that cancel
ROWS = [([("A", 0), ("H", 1)], [("AH", 1), ("W", 1)]), ([("AH", 1)], [("C", 1), ("W", 0)]), ([("C", 1), ("W", 1)], [("E", 0), ("H", 1)])]


@figure("o1-04-steps-and-sum", size=(FULL, H), aspect="auto", kind="drawing",
        alt="Three steps written as lines of formulas. The oxonium ion on the left of step 1 and on the right of step 3 is "
            "struck out, and so are the protonated alcohol, the ion with a plus sign at carbon and one molecule of water. The "
            "sum: 2-methylpropan-2-ol gives 2-methylpropene and water.")
def steps_and_sum(c):
    page(c, FULL, H)
    x = (2.75, 4.15, 5.25, 6.15, 7.0, 9.0, 10.4, 11.8)
    for k, (left, right) in enumerate(ROWS):
        y = 4.55 - 0.8 * k
        words(c, 0.3, y, f"step {k + 1}", "mutedtext", "right")
        for side, (p, q, r) in ((left, (x[0], x[1], x[2])), (right, (x[5], x[6], x[7]))):
            for t, px in zip(side, (p, r), strict=False):
                f, n = NAME[t[0]], t[1]
                c.label((px, y), f, pos="center")
                if n:
                    w = 1.15 if t[0] in ("AH", "C") else 0.62
                    c.segment((px - w, y - 0.16), (px + w, y + 0.16), color="accent", width=1.0)
            if len(side) == 2:
                words(c, q, y, "+")
        both(c, (6.4, y), 0.9)
    c.segment((0.3, 2.4), (13.1, 2.4), color="ink", width=0.8)
    words(c, 0.3, 1.85, "sum", "ink", "right")
    c.label((x[0], 1.85), NAME["A"], pos="center")
    both(c, (6.4, 1.85), 0.9)
    c.label((x[5], 1.85), NAME["E"], pos="center")
    words(c, x[6], 1.85, "+")
    c.label((x[7], 1.85), NAME["W"], pos="center")
    words(c, 6.7, 0.7, "What is made in one step and used in another is struck out, and so is the acid.", "mutedtext")
