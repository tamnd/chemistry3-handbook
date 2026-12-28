"""P10, Chapter 7, opening. A date in three views."""

from _p10_07 import CARBON, COUNT, card, daughter, draw_curve, mother, page, slice_of_wood, words

from chb.figlib import FULL, figure

H = 2.95
COLOURS = "real"


@figure("p10-07-three-views-a-date", size=(FULL, H), kind="three-views",
        alt="Three views of a date. What you see: the end of a trunk with its rings. What happens: of sixteen full discs four have become open ones, atom by atom. What you write down: a level line, the count, that meets the falling curve of the years.")
def draw(c):
    page(c, FULL, H)
    card(c, 0.1, 0.1, 4.4, 7.35, "What you see")
    slice_of_wood(c, 2.25, 4.1, 1.65, rings=9)
    words(c, 2.25, 1.0, ["Wood, with a ring", "for each summer."])
    card(c, 4.55, 0.1, 8.95, 7.35, "What happens")
    for k in range(16):
        x, y = 5.4 + 0.9 * (k % 4), 5.6 - 0.98 * (k // 4)
        (daughter if k in (2, 5, 11, 12) else mother)(c, x, y, 0.2, CARBON)
    words(c, 6.75, 1.0, ["Atoms go, one by one.", "Nobody knows the next."])
    card(c, 9.1, 0.1, 13.35, 7.35, "What you write down")

    def at(y, v):
        return 9.75 + 3.3 * (y + 460) / 330, 2.3 + 3.7 * (v - 2060) / 400

    c.path([at(-460, 2470), at(-460, 2060), at(-125, 2060)], width=1.0)
    draw_curve(c, at, -460, -130, step=3)
    c.segment(at(-460, 2250), at(-130, 2250), color=COUNT, width=1.6, dash="dashed")
    words(c, *at(-215, 2300), "the count", colour=COUNT)
    words(c, *at(-290, 2033), "years", colour="mutedtext")
    words(c, 11.2, 1.0, ["A count that meets", "a curve."])
