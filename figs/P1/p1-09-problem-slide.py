"""P1, Chapter 9, fig:bon-problem-slide. A layer of KBr seen from above, with three ways to move the layer on top of it."""

from _p1_09 import MARK, PULL, PUSH

from chb.figlib import HALF, figure, tint

SIDE = 5


@figure("p1-09-problem-slide", size=(HALF, 2.5), kind="crystal",
        alt="A square layer of 25 ions seen from above, potassium and bromide in turn. Three arrows start at bromide "
            "ions. Arrow 1 goes one ion to the right. Arrow 2 goes along the diagonal to the next bromide ion. Arrow 3 goes half as "
            "far along the diagonal.")
def problem_slide(c):
    for x in range(SIDE):
        for y in range(SIDE):
            minus = (x + y) % 2 == 0
            c.circle((x, y), 0.52 if minus else 0.42, fill=tint("#661411" if minus else "#8F40D4", 0.72), width=0.6)
            c.label((x, y - 0.08), "\\mathrm{Br}^-" if minus else "\\mathrm{K}^+", pos="center", size="scriptsize")
    for n, (a, b, colour) in enumerate((((0, 4), (1, 4), PUSH), ((1, 1), (2, 2), MARK), ((3, 1), (3.5, 1.5), PULL)), 1):
        a, b = [(p[0], p[1] + 0.26) for p in (a, b)]
        c.arrow(a, b, color=colour, width=1.8)
        c.circle(a, 0.17, fill="white", color=colour, width=1.0)
        c.label(a, str(n), color=colour, pos="center", size="scriptsize")
