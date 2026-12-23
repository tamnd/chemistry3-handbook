"""F7, Chapter 1, fig:kal-element. One axis, the element, and the three moves that are done about it."""

from _f7 import SAME, TURN, around, axis, mark, page
from _f7_01 import DARK, polar

from chb.figlib import FULL, elements, figure, models, molecules


@figure("f7-01-element-and-move", size=(FULL, 2.2), kind="structure",
        alt="Left, a molecule of ammonia with one blue axis through it: the element, where you do it. Right, three small views from the top with the numbers 1, 2 and 3 at the hydrogen atoms: nothing, a turn by one third, and a turn by two thirds: the moves, what you do.")
def element(c):
    page(c, FULL, 2.2)
    v = (30, 14, 1.15, (2.0, 2.55))
    models.molecule(c, molecules.structure("structures/ammonia.yaml"), *v[:2], scale=v[2], at=v[3], more=axis(c, (0, 1, 0), 3, *v, half=1.25))
    c.text((2.0, 5.1), "the element: where")
    c.segment((4.3, 0.3), (4.3, 5.2), color="light", width=0.8)
    c.text((8.9, 5.1), "the moves: what you do")
    for k, (name, color) in enumerate((("E", SAME), ("C_3", TURN), ("C_3^2", TURN))):
        at = (5.9 + 3.0 * k, 2.75)
        for j in range(3):
            p = polar(0.95, 90 + 120 * (j + k), at)
            c.segment(at, p, width=1.3)
            c.circle(p, 0.27, fill="white", color=DARK, width=0.9)
            c.text(p, str(j + 1), gap=0, size="footnotesize", tick=True)
        elements.atom(c, at, "N", 0.3, "none")
        mark(c, at, 3, 0.15)
        if k:
            around(c, at, 1.4, 90, 120 * k)
        c.label((at[0], 0.65), name, pos="center", color=color)
