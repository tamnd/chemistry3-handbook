"""F7, Chapter 9, fig:see-partners. Four patterns on a square and the moves that carry plus to minus."""

from _f7 import MIRROR, TURN, page
from _f7_01 import cross
from _f7_09 import polar, sign, tiles

from chb.figlib import FULL, figure

FOUR = (("x", lambda x, y: x, "mirror"), ("xy", lambda x, y: x * y, "mirror"), ("x^2 - y^2", lambda x, y: x * x - y * y, "turn"), ("x^2", lambda x, y: x * x, None))
MOVES = {"mirror": lambda x, y: (-x, y), "turn": lambda x, y: (-y, x)}


@figure("f7-09-plus-has-its-minus", size=(FULL, 2.2), kind="drawing",
        alt="Four squares with patterns. The pattern x is plus on the right and minus on the left, and the mirror between left and right exchanges them. The pattern x y has plus in two opposite corners, and the same mirror exchanges plus and minus. The pattern x squared minus y squared has plus at the left and the right and minus above and below, and a turn by 90 degrees exchanges them. The pattern x squared is plus at the left and the right and nowhere minus. No move helps.")
def patterns(c):
    page(c, FULL, 2.2)
    for k, (name, f, how) in enumerate(FOUR):
        x, y = 1.75 + 3.32 * k, 3.25
        tiles(c, (x, y), f, 1.2)
        for a in (-0.75, 0, 0.75):
            for b in (-0.75, 0, 0.75):
                if abs(f(a, b)) > 0.4:
                    sign(c, (x + 1.2 * a, y + 1.2 * b), f(a, b) > 0)
        c.label((x, 5.1), name, pos="center")
        if how:
            m = MOVES[how]
            assert all(abs(f(*m(a / 7, b / 7)) + f(a / 7, b / 7)) < 1e-12 for a in range(-7, 8) for b in range(-7, 8))
        if how == "mirror":
            c.segment((x, 1.8), (x, 4.7), color=MIRROR, width=1.8, dash="dashed")
            c.text((x, 1.4), "mirror", size="small", color=MIRROR)
        elif how == "turn":
            pts = [polar(0.5, a, (x, y)) for a in range(-20, 61, 5)]
            c.path(pts, color=TURN, width=1.8)
            c.arrow(pts[-2], polar(0.5, 70, (x, y)), color=TURN, width=1.8)
            c.text((x, 1.4), "turn by 90°", size="small", color=TURN)
        else:
            c.text((x, 1.4), "no move helps", size="small", color="mutedtext")
        c.text((x, 0.6), "sum: 0" if how else "sum: open")
