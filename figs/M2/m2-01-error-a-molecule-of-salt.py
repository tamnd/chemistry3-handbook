"""M2, Chapter 1, fig:cub-error-molecule. The wrong picture with separate pairs, and one sodium ion with its six equal neighbours."""

from _m2_01 import A, FULL, GREY, RIGHT, W, WRONG, Scene, ball, cross, hook, page, panels, words
from chb.figlib import figure

STEPS = [(1, 0, 0), (-1, 0, 0), (0, 1, 0), (0, -1, 0), (0, 0, 1), (0, 0, -1)]
R = A / 2
assert round(R, 1) == 282.0


@figure("m2-01-error-a-molecule-of-salt", size=(FULL, 2.3), kind="crystal",
        alt="Left, with a cross: twelve separate pairs of one sodium and one chloride ion with wide gaps between the pairs. Right: a sodium ion in the middle of six chloride ions, left and right, in front and behind, above and below, each at 282 pm.")
def f(c):
    page(c, FULL, 2.3)
    x = panels(c, (0.05, 6.75, W - 0.05), 0.1, 5.2, ("pairs that do not exist", "six equal neighbours"))
    for i in range(4):
        for j in range(3):
            p = (x[0] - 2.35 + 1.55 * i, 1.75 + 1.2 * j)
            ball(c, (p[0] + 0.47, p[1]), "Na", 0.2, show="none")
            ball(c, p, "Cl", 0.31, show="none")
    cross(c, x[0] - 1.7, 0.55, 0.15)
    words(c, x[0] + 0.2, 0.55, "one partner each", WRONG)
    s = Scene(c, (x[1], 3.05), 1.55, 27, 17, middle=(0, 0, 0))
    for q in STEPS:
        s.line((0, 0, 0), q, "muted", 1.4)
        s.ball(q, "Cl", 0.21, show="none")
    s.ball((0, 0, 0), "Na", 0.14, show="none")
    s.paint()
    q = s.on((0, 0, 0.5))
    words(c, q[0] + 0.15, q[1] + 0.1, f"{R:.0f} pm", GREY, pos="right")
    hook(c, x[1] - 2.3, 0.55, 0.15)
    words(c, x[1] + 0.25, 0.55, "six times the same distance", RIGHT)
