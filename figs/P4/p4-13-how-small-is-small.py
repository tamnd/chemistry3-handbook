"""P4, Chapter 13, fig:jum-how-small-is-small. What is left at t = tau against the size of the push."""

from _p4_13 import FULL, HIDDEN, USED, frame, left, page

from chb.figlib import figure


@figure("p4-13-how-small-is-small", size=(FULL, 2.6), kind="graph",
        alt="The part that is left after one relaxation time against the push from minus 40 to plus 40 percent of A. The full line falls slowly from 0.40 to 0.34. The dashed line stands level at 0.368. They "
            "cross at zero.")
def small(c):
    page(c, FULL, 2.6)
    f = frame(c, (-40, 40), (0.30, 0.42), (1.4, 1.05, 11.8, 5.6))
    f.axes("\\mathrm{push}", "\\mathrm{left\\ at\\ } t = \\tau", "\\%\\,of\\,[A]", "", xticks=(-40, -20, 0, 20, 40), yticks=(0.30, 0.34, 0.38, 0.42),
           yticklabels=["0.30", "0.34", "0.38", "0.42"], over=0.3)
    f.curve(lambda p: 0.3679, -40, 40, color="muted", width=1.2, dash="dashed")
    f.curve(lambda p: left(1, p / 100), -40, 40, color=USED, width=2.2)
    for p in (-30, 1, 5, 10, 30):
        c.point(f(p, left(1, p / 100)), color=USED, r=1.9)
    c.text(f(-39, 0.361), "the exponential", pos="right", gap=0, color="muted")
    c.text(f(-18, 0.394), "with the square", pos="right", gap=0, color=USED)
    c.text(f(-20, 0.316), "too little of A and B", pos="center", color=HIDDEN)
    c.text(f(20, 0.316), "too much of A and B", pos="center", color=HIDDEN)
