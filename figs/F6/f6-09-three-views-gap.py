"""F6, Chapter 9, fig:crd-three-views. One gap in three views: an empty dish, the four neighbours, and the sums."""

from _f6_09 import FULL, GREY, SOFT, SOURCE, card, empty, figure, page, say, tint

TITLES = ("(a) What you see", "(b) What stands around it", "(c) What the numbers say")


@figure("f6-09-three-views-gap", size=(FULL, 2.55), aspect="auto", kind="three-views",
        alt="Three frames. A: an empty glass dish. B: an empty place with a question mark, aluminium 27.4 above it, indium 113.4 below, zinc 65.2 on the left and arsenic 75 on the right behind a second empty place. "
            "C: weight about 69, volume 11.7 cubic centimetres, 69 divided by 11.7 is 5.9 grams in a cubic centimetre.")
def views(c):
    page(c, FULL, 2.55)
    x0 = [0.05 + 4.52 * k for k in range(3)]
    for x, title in zip(x0, TITLES, strict=True):
        say(c, x + 2.16, 6.15, title)
        c.rounded_rect(x, 0.05, x + 4.32, 5.8, 0.12, color=GREY, width=0.8)
    x = x0[0] + 2.16
    side = [(-1.45, 0.75), (-1.35, 0.1), (-1.1, 0.0), (1.1, 0.0), (1.35, 0.1), (1.45, 0.75)]
    c.polygon([(x + u, 2.7 + v) for u, v in side], color=None, fill="#EAF4F8")
    c.path([(x + u, 2.7 + v) for u, v in side], color="#7FA3B5", width=1.6)
    c.polygon([(x + 1.45 * u, 3.45 + 0.16 * v) for u, v in ((-1, 0), (-0.7, 0.7), (0, 1), (0.7, 0.7), (1, 0), (0.7, -0.7), (0, -1), (-0.7, -0.7))], color="#7FA3B5", fill="white", width=1.0)
    say(c, x, 1.3, "an empty dish", color=GREY)
    x, y = x0[1] + 0.62, 2.95
    size = {"w": 0.96, "h": 0.95}
    card(c, x, y, "Zn", **size)
    empty(c, x + 1.03, y, "?", color=SOURCE, fill=tint(SOURCE, 0.9), **size)
    empty(c, x + 2.06, y, "", color=SOFT, **size)
    card(c, x + 3.09, y, "As", **size)
    card(c, x + 1.03, y + 1.45, "Al", **size)
    card(c, x + 1.03, y - 1.45, "In", "113.4", **size)
    x = x0[2] + 2.16
    say(c, x, 4.75, "weight: about 69")
    say(c, x, 3.95, r"room: about 11.7 cm$^3$")
    say(c, x, 2.7, r"$\dfrac{69}{11.7} = 5.9$", size="normalsize", color=SOURCE)
    say(c, x, 1.3, r"5.9 g in one cm$^3$", color=SOURCE)
