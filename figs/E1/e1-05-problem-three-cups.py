"""E1, Chapter 5, fig:tea-exr-cups. Three cups with powder, drink and dissolved mass, for a problem."""

from _e1_05 import COFFEE, MILD, mug, page, quad, say, tint

from chb.figlib import FULL, figure

CUPS = ((12, 200, 2.4), (20, 200, 3.2), (10, 200, 2.2))
assert [(round(100 * d / w, 1), round(100 * d / g)) for g, w, d in CUPS] == [(1.2, 20), (1.6, 16), (1.1, 22)]


@figure("e1-05-problem-three-cups", size=(FULL, 2.2), kind="drawing",
        alt="Three cups of 200 g. Cup 1: 12 g of powder, 2.4 g dissolved. Cup 2: 20 g of powder, 3.2 g dissolved. Cup 3: 10 g of powder, 2.2 g dissolved.")
def cups(c):
    page(c, FULL, 2.2)
    for k, (g, w, d) in enumerate(CUPS):
        x = 1.6 + 4.6 * k
        mug(c, x, 2.35, 2.1, 1.95, 0.8, tint(COFFEE, 0.35 - 0.7 * (d - 2.2) / 2))
        say(c, x, 4.75, rf"\textbf{{cup {k + 1}}}, {w} g of drink")
        say(c, x + 1.55, 2.55, f"{d} g", pos="right")
        say(c, x + 1.55, 2.13, "dissolved", pos="right")
        quad(c, x - 0.075 * g, 1.15, x + 0.075 * g, 1.7, fill=MILD, colour=COFFEE)
        say(c, x, 0.75, f"{g} g of dry powder")
