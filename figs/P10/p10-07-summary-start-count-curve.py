"""P10, Chapter 7, summary. From the thing to the range of years."""

from _p10_07 import CARBON, COUNT, CURVE, card, chances, daughter, draw_curve, hill, leaf, mother, page, ranges, words

from chb.figlib import FULL, figure

H = 2.6
COLOURS = "real"


@figure("p10-07-summary-start-count-curve", size=(FULL, H), kind="drawing",
        alt="Four cards joined by arrows. The event: a leaf dies and the clock closes. The count: full and open discs. The curve, or a second clock: a wavy line that a level line meets. The range: two hills of years.")
def draw(c):
    page(c, FULL, H)
    for k, (title, what) in enumerate((("the event", ["a door shuts:", "nothing in or out"]), ("the count", ["mothers against", "a standard"]), ("the curve", ["or a second clock", "beside the first"]), ("the range", ["with its chance,", "never one year"]))):
        x = 0.1 + 3.42 * k
        card(c, x, 0.1, x + 3.0, 6.5, title)
        words(c, x + 1.5, 0.95, what)
        if k < 3:
            c.arrow((x + 3.03, 3.6), (x + 3.4, 3.6), color=CARBON, width=2.2)
    leaf(c, 1.7, 3.6, 0.85, 32)
    for k in range(12):
        (daughter if k in (1, 6, 8) else mother)(c, 4.2 + 0.54 * (k % 4), 4.4 - 0.75 * (k // 4), 0.18, CARBON)

    def at(y, v):
        return 7.25 + 2.3 * (y + 450) / 300, 2.3 + 2.7 * (v - 2060) / 400

    c.path([at(-450, 2460), at(-450, 2060), at(-145, 2060)], width=1.0)
    draw_curve(c, at, -450, -150, step=4, colour=CURVE)
    c.segment(at(-450, 2250), at(-150, 2250), color=COUNT, width=1.4, dash="dashed")

    def low(y, v):
        return 10.6 + 2.5 * (y + 450) / 300, 2.6 + 1.9 * v

    p = chances(2250, 25, -900, -1)
    hill(c, low, p, -450, -150, max(p.values()), ranges(2250, 25, -900, -1))
    c.segment(low(-450, 0), low(-145, 0), width=1.0)
