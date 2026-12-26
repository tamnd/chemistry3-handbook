"""T2, Chapter 5, fig:cnv-test-that-tells. A jar that is stirred well, a jar that is stirred slowly, and the large tank."""

from _t2 import GREY, RIGHT, SUGAR, WRONG, cross, hook, words
from _t2_05 import SMALL, grow, math, page, tank

from chb.figlib import FULL, figure

SLOW = SMALL["time"] * grow("power")["time"]
assert round(SLOW) == 13 and round(10 * grow("power")["turns"], 1) == 2.2


def streaks(c, x, y, w, h, n):
    """Colour that is not spread yet: a few bands that wind through the tank."""
    for j in range(n):
        z = y + h * (0.32 + 0.6 * j / n)
        pts = [(x + w * (0.08 + 0.84 * k / 40), z + 0.09 * h * math.sin(0.35 * k + 1.9 * j) + 0.03 * h * math.sin(0.9 * k + j)) for k in range(41)]
        c.path(pts, color=SUGAR, width=1.6)


@figure("t2-05-test-that-tells", size=(FULL, 3.1), kind="story",
        alt="Three tanks. The first is small and evenly pink after 3 seconds. The second is as small, with bands of colour that are still "
            "there, and it needs 13 seconds. The third is large, with the same bands and the same 13 seconds. A cross stands below the "
            "first and a hook below the second.")
def views(c):
    page(c, FULL, 3.1)
    tank(c, 1.4, 2.7, 1.5, colour=SUGAR)
    tank(c, 5.2, 2.7, 1.5)
    streaks(c, 5.2, 2.7, 1.5, 1.4, 3)
    tank(c, 9.1, 2.7, 3.3)
    streaks(c, 9.1, 2.7, 3.3, 3.1, 4)
    for x, a in ((2.15, "jar of 1 L"), (5.95, "jar of 1 L"), (10.75, "tank of 1000 L")):
        words(c, x, 7.5, a)
    for x, turns, t, ink in ((2.15, "10 turns a second", "mixed after 3 s", GREY), (5.95, "2.2 turns a second", "mixed after 13 s", SUGAR), (10.75, "2.2 turns a second", "mixed after 13 s", SUGAR)):
        words(c, x, 2.2, turns)
        words(c, x, 1.75, t, colour="ink" if ink == GREY else ink)
    cross(c, 2.15, 1.1)
    words(c, 2.15, 0.55, "it says: all is well", colour=WRONG)
    hook(c, 5.95, 1.1)
    words(c, 5.95, 0.55, "it tells the truth", colour=RIGHT)
    c.arrow((7.6, 1.75), (9.1, 1.75), color=RIGHT, width=1.4, both=True)
