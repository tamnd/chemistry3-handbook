"""Q1, Chapter 13, fig:scf-electrons-see-points. Two points that push each other, and two clouds with one number."""
from _q1_13 import FULL, KINETIC, ONE, TOTAL, TWO, FILL, box, lines, nucleus, page, tint

from chb.figlib import figure


@figure("q1-13-error-electrons-see-points", size=(FULL, 2.6), kind="drawing",
        alt="Left, under the words what people imagine: a helium nucleus, two electrons as points near to each other with arrows that push them apart, and dashed paths where they come from. "
            "Right, under the words what is computed: the same nucleus in two smooth clouds, a blue and an orange one, drawn beside each other, and between them one number, J equals 1.026.")
def two(c):
    page(c, FULL, 2.6)
    c.segment((6.3, 0.2), (6.3, 6.4), color="light", width=0.9)
    c.text((3.1, 6.2), "what people imagine", color="muted")
    c.text((9.85, 6.2), "what the method computes", color="muted")
    nucleus(c, (3.1, 3.2), "He", r=0.22)
    p, q = (3.75, 4.4), (4.45, 3.9)
    c.path([(1.3, 2.4), (1.5, 3.9), (2.5, 4.7), p], color=ONE, width=0.9, dash="dashed")
    c.path([(3.2, 1.6), (4.6, 1.8), (5.0, 2.9), q], color=TWO, width=0.9, dash="dashed")
    for s, colour, tip in ((p, ONE, (3.1, 4.87)), (q, TWO, (5.1, 3.43))):
        c.path([s, tip], color=KINETIC, width=1.5, arrow="->")
        c.circle(s, 0.13, color=None, fill=colour)
    lines(c, 3.1, 0.95, "a push that changes", "from moment to moment")
    for x, colour, name in ((7.95, ONE, "electron 1"), (11.75, TWO, "electron 2")):
        for k in range(8):
            c.circle((x, 3.4), 1.35 - 0.165 * k, color=None, fill=tint(colour, 0.92 - 0.08 * k), layer=FILL)
        nucleus(c, (x, 3.4), "He", r=0.22)
        c.text((x, 5.2), name, color=colour)
    c.path([(9.35, 3.4), (10.35, 3.4)], color=KINETIC, width=1.5, arrow="<->")
    box(c, 8.35, 0.25, 11.35, 1.4, "one number", "", color=TOTAL, k=0.94)
    c.label((9.85, 0.58), r"J = 1.026\ E_\mathrm{h}", pos="center")
