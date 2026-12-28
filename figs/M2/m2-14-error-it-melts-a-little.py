"""M2, Chapter 14, fig:flp-error. The idea that a solid melts a little when it changes its form, beside squares that turn at their joints."""

from _m2_14 import (
    BAD,
    FULL,
    HOT,
    MAIN,
    arrow,
    card,
    cross,
    figure,
    lean,
    math,
    np,
    page,
    say,
    tint,
)


@figure("m2-14-error-it-melts-a-little", size=(FULL, 2.7), kind="drawing",
        alt="Left, crossed out: a net of tilted squares, then the same squares lying apart without any order in a pale liquid, then a net of straight squares. Right: a net of tilted squares "
            "and a net of straight squares, linked at all corners in both.")
def error(c):
    page(c, FULL, 2.7)
    say(c, 3.7, 6.3, "the idea: it melts for a moment")
    lean(c, 0.65, 2.65, 3, 3, 0.42, 16)
    arrow(c, (2.3, 3.2), (2.8, 3.2))
    card(c, 2.95, 2.05, 4.95, 4.35, r=0.15, color=None, fill=tint(HOT, 0.85))
    for x, y, turn in ((3.35, 2.5, 12), (4.1, 2.45, 51), (4.6, 3.05, 25), (3.45, 3.2, 70), (4.05, 3.35, 5), (3.4, 3.95, 38), (4.45, 3.95, 62)):
        ends = [(x + 0.3 * math.cos(math.radians(turn + 90 * k)), y + 0.3 * math.sin(math.radians(turn + 90 * k))) for k in range(4)]
        c.polygon(ends, color="ink", width=0.7, fill=tint(HOT, 0.6), layer=MAIN)
    arrow(c, (5.1, 3.2), (5.6, 3.2))
    lean(c, 6.1, 2.6, 3, 3, 0.42, 0, ink=HOT)
    cross(c, 3.95, 3.2, r=1.45, ink=BAD, width=2.2)
    say(c, 10.8, 6.3, "what quartz does")
    lean(c, 8.9, 2.65, 3, 3, 0.42, 16)
    arrow(c, (10.55, 3.2), (11.15, 3.2))
    lean(c, 11.65, 2.6, 3, 3, 0.42, 0, ink=HOT)
    say(c, 3.7, 0.9, "all links open and close again")
    say(c, 10.8, 0.9, "each link stays, all squares turn")
    assert np.isclose(math.cos(math.radians(16)), 0.9613, atol=1e-3)
