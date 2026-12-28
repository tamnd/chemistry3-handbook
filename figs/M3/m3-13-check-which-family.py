"""M3, Chapter 13. Four parts with their histories, for a check question."""

from _m3 import BACK, GREY, page, rect, says, tint, words

from chb.figlib import FULL, figure


@figure("m3-13-check-which-family", size=(FULL, 3.0), kind="drawing",
        alt="A table with four parts. a, a clip of plastic on a roof: fifteen summers in the sun, almost no load, snaps like a "
            "biscuit. b, the axle of a cart: two million turns with half the load it bears once, smooth face with curves. c, a rod "
            "in a furnace: five years red hot with one steady load, three centimetres longer. d, a water pipe in wet soil: the "
            "pressure went up and down each night, a thin wall with pits, and a crack at one of them.")
def views(c):
    page(c, FULL, 3.0)
    xs = (0.3, 1.0, 4.6, 9.15, 13.16)
    words(c, 1.15, 7.2, "the part", pos="right", gap=0, colour="mutedtext")
    words(c, 4.7, 7.2, "its history", pos="right", gap=0, colour="mutedtext")
    words(c, 9.25, 7.2, "what one sees", pos="right", gap=0, colour="mutedtext")
    rows_ = ((["a clip of plastic", "on a roof"], ["15 summers in the sun,", "almost no load"], ["it snaps like a biscuit"]),
             (["the axle of a cart"], ["2 million turns with half", "of what it bears once"], ["a smooth part with", "curves, a rough rest"]),
             (["a rod in a furnace"], ["5 years red hot,", "one steady load"], ["it is 3 cm longer"]),
             (["a water pipe", "in wet soil"], ["the pressure went up", "and down each night"], ["a thin wall with pits,", "a crack at one of them"]))
    for k, r in enumerate(rows_):
        y1 = 6.85 - 1.5 * k
        rect(c, xs[0], y1 - 1.4, xs[-1], y1, colour="light", width=0.8, fill=tint(GREY, 0.95 if k % 2 else 0.88), layer=BACK)
        words(c, 0.67, y1 - 0.7, rf"\textbf{{{'abcd'[k]}}}")
        for x, t in zip(xs[1:], r):
            for j, line_ in enumerate(t):
                words(c, x + 0.15, y1 - 0.7 + 0.4 * ((len(t) - 1) / 2 - j), line_, pos="right", gap=0)
    says(c, 13.16, 0.35, "invented")
