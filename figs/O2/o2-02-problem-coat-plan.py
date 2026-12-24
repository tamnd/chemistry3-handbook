"""O2, Chapter 2, fig:add-problem-coat. A ring with an aldehyde and a ketone, and the aim. The way between them is the task."""

from _o2_02 import FULL, figure, page, place, ring, say, sign, sk

H = 1.7


@figure("o2-02-problem-coat-plan", size=(FULL, H), aspect="auto", kind="structure",
        alt="Left the start, a ring of six with C=O in the ring and a CHO group on the opposite side. An arrow with a question mark goes to the aim, the same ring with an OH group in the place of "
            "the ketone and with the CHO group as it was.")
def coat_plan(c):
    page(c, FULL, H)
    sk(c, "4-oxocyclohexane-1-carbaldehyde", 3.2, 2.45, bond=0.85)
    sign(c, 6.75, 2.45, "->", 1.5, "?")
    sk(c, "4-hydroxycyclohexane-1-carbaldehyde", 10.4, 2.45, bond=0.85)
    say(c, 3.2, 0.4, "the start")
    say(c, 10.4, 0.4, "the aim")
