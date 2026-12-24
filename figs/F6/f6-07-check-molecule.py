"""F6, Chapter 7, fig:krl-check-molecule. The same line with fine steps, for the check question."""

from _f6_07 import AIR, GREY, INK, figure, page, say, tint


@figure("f6-07-check-molecule", size=(4.5, 2.85), aspect="auto", kind="graph",
        alt="A graph with fine lines. Across the density against air from 0 to 2 in steps of 0.1, up the weight of the molecule from "
            "0 to 60 in steps of 5. A straight line goes from zero to 57.7 at the density 2.")
def check_molecule(c):
    page(c, 4.5, 2.85)
    X = lambda d: 1.45 + 4.7 * d
    Y = lambda m: 1.2 + 0.085 * m
    for m in range(0, 61, 5):
        c.segment((X(0), Y(m)), (X(2), Y(m)), color=tint(GREY, 0.82 if m % 10 else 0.55), width=0.6)
        if m % 10 == 0:
            say(c, X(0) - 0.15, Y(m), str(m), pos="left", color=GREY)
    for k in range(21):
        c.segment((X(k / 10), Y(0)), (X(k / 10), Y(60)), color=tint(GREY, 0.82 if k % 5 else 0.55), width=0.6)
        if k % 5 == 0:
            say(c, X(k / 10), Y(0) - 0.35, f"{k / 10:g}", color=GREY)
    c.path([(X(0), Y(61)), (X(0), Y(0)), (X(2.05), Y(0))], color=GREY, width=1.2)
    c.segment((X(0), Y(0)), (X(2), Y(2 * AIR)), color=INK, width=1.8)
    say(c, X(1), 0.3, "density against air", color=GREY)
    say(c, 0.05, Y(61) + 0.32, "weight of the molecule, hydrogen = 2", pos="right", color=GREY)
