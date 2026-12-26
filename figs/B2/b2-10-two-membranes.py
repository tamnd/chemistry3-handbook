"""B2, Chapter 10, fig:rsp-two-membranes. A mitochondrion, cut open, and a piece of its inner membrane."""

from _b2_10 import LABEL, card, folds, lines, machine, mitochondrion, page, say, two, wall
from chb.figlib import BACK, FULL, figure

H = 3.1


@figure("b2-10-two-membranes", size=(FULL, H), kind="drawing",
        alt="Left, a long brown body with a smooth outer line and an inner line that goes in many folds. The room in the inner line is named inside, "
            "the matrix, and the narrow room between the lines is named outside. Right, a piece of the inner membrane from the side: two rows of "
            "heads with machines between them, outside above and inside below.")
def draw(c):
    page(c, FULL, H)
    mitochondrion(c, 4.4, 3.9, 3.85, 2.05, 5, 0.17)
    c.circle((7.3, 4.55), 0.36, color=LABEL, width=1.4)
    for u, v in ((9.35, 6.3), (9.35, 1.5)):
        c.segment((7.45, 4.9 if v > 4 else 4.2), (u, v), color="light", width=0.8, dash="dashed", layer=BACK)
    card(c, 9.35, 1.5, 13.4, 6.3)
    wall(c, 9.42, 13.33, 3.35, 4.45, back=False)
    machine(c, 9.85, 2.85, 10.6, 4.8)
    machine(c, 11.05, 3.2, 11.65, 4.9)
    machine(c, 12.2, 2.95, 12.95, 4.75)
    say(c, 11.37, 5.6, "outside")
    say(c, 11.37, 2.1, "inside")
    for a, b, t, pos in (((1.6, 6.85), (2.35, 5.65), "outer membrane, smooth", "right"), ((5.35, 6.85), (5.85, 5.2), "inner membrane, with folds", "right")):
        c.segment((a[0], a[1] - 0.22), b, color="ink", width=0.8)
        say(c, a[0] - 0.2, a[1], t, pos)
    c.segment((1.6, 1.3), (2.45, 2.9), width=0.8)
    say(c, 1.75, 1.0, r"\textbf{inside:} the matrix")
    c.segment((5.4, 2.06), (5.75, 1.3), width=0.8)
    lines(c, 6.0, 1.0, (r"\textbf{outside:} the narrow room", "between the two"))
    say(c, 11.37, 1.0, "a piece of the inner membrane", color="mutedtext")
    say(c, 1.75, 0.5, "not to scale", color="mutedtext")
