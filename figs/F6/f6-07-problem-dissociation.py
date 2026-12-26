"""F6, Chapter 7, fig:krl-half-broken. The density of the vapour when a part of the molecules has fallen into two."""

from _f6_07 import AIR, GREY, INK, figure, page, say, tint


WHOLE = 32 + 5 * 35.5
assert WHOLE == 209.5 and round(WHOLE / AIR, 2) == 7.26 and round(WHOLE / AIR / 2, 2) == 3.63


@figure("f6-07-problem-dissociation", size=(4.77, 2.85), aspect="auto", kind="graph",
        alt="A graph. Across, the part of the molecules that has fallen apart from 0 to 1; up, the density against air from 3 to 8. A "
            "curve falls from 7.26 at 0 to 3.63 at 1, steeply first and then more slowly.")
def problem_dissociation(c):
    page(c, 4.77, 2.85)
    X = lambda a: 1.4 + 9.9 * a
    Y = lambda d: 1.25 + 1.06 * (d - 3)
    for k in range(21):
        c.segment((X(k / 20), Y(3)), (X(k / 20), Y(8)), color=tint(GREY, 0.82 if k % 4 else 0.6), width=0.5)
        if k % 4 == 0:
            say(c, X(k / 20), Y(3) - 0.35, f"{k / 20:g}", color=GREY)
    for k in range(21):
        d = 3 + k / 4
        c.segment((X(0), Y(d)), (X(1), Y(d)), color=tint(GREY, 0.82 if k % 4 else 0.6), width=0.5)
        if k % 4 == 0:
            say(c, X(0) - 0.15, Y(d), f"{d:g}", pos="left", color=GREY)
    c.path([(X(0), Y(8.05)), (X(0), Y(3)), (X(1.02), Y(3))], color=GREY, width=1.2)
    c.path([(X(k / 100), Y(WHOLE / AIR / (1 + k / 100))) for k in range(101)], color=INK, width=2.0)
    say(c, X(0.03), Y(7.45), "all molecules whole", pos="right")
    say(c, X(0.99), Y(4.4), "all in two", pos="left")
    say(c, 0.05, Y(8.05) + 0.3, "density against air", pos="right", color=GREY)
    say(c, X(0.5), 0.35, "part that has fallen apart", color=GREY)
