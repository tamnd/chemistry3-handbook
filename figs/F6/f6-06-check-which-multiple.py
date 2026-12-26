"""F6, Chapter 6, fig:atw-check-multiple. A heavy metal with the heat 0.031 and three weights that its analyses allow."""

from _f6_06 import GREY, SOURCE, TODAY, dot, figure, page, say, tint


H, WEIGHTS = 0.031, (97, 194, 388)
assert [round(H * a, 1) for a in WEIGHTS] == [3.0, 6.0, 12.0]


@figure("f6-06-check-which-multiple", size=(4.5, 2.4), aspect="auto", kind="graph",
        alt="A graph. Across: the weight of the atom, oxygen as 16, from 0 to 400. Up: the specific heat, from 0 to 0.08. A falling "
            "curve shows where the product is 6.0. At the height 0.031 stand three points at 97, 194 and 388.")
def check_which_multiple(c):
    page(c, 4.5, 2.4)
    X = lambda a: 1.3 + 0.0237 * a
    Y = lambda h: 1.2 + 52 * h
    for h in (0, 2, 4, 6, 8):
        c.segment((X(0), Y(h / 100)), (X(400), Y(h / 100)), color=tint(GREY, 0.75), width=0.6)
        say(c, X(0) - 0.15, Y(h / 100), f"{h / 100:.2f}" if h else "0", pos="left", color=GREY)
    for a in range(0, 401, 100):
        c.segment((X(a), Y(0) - 0.08), (X(a), Y(0)), color=GREY, width=0.9)
        say(c, X(a), Y(0) - 0.38, str(a), color=GREY)
    c.path([(X(0), Y(0.082)), (X(0), Y(0)), (X(400) + 0.2, Y(0))], color=GREY, width=1.2)
    c.path([(X(a), Y(6 / a)) for a in range(75, 401)], color=TODAY, width=2.0)
    for a in WEIGHTS:
        dot(c, X(a), Y(H), r=0.12)
        say(c, X(a), Y(H) - 0.42, str(a), color=SOURCE)
    say(c, X(150), Y(0.066), "on the curve the product is 6.0", pos="right", color=TODAY)
    say(c, X(200), 0.3, "weight of the atom, oxygen = 16", color=GREY)
