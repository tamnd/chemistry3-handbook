"""P6, Chapter 7, fig:keq-same-k. The number of HD molecules among 200, from the cards and from the sums."""

from _p6_07 import FULL, GREY, MANY, SMALL, k_hd, page, rect, share_hd, words

from chb.figlib import figure

SET = ((83, 84), (195, 92), (298, 95), (2000, 100))


@figure("p6-07-error-same-atoms-same-k", size=(FULL, 2.5), kind="graph",
        alt="Of 200 molecules the cards give 100 HD at each temperature. The sums give 84 at 83 kelvin, 92 at 195, 95 at 298 and 100 at 2000 kelvin.")
def f(c):
    page(c, FULL, 2.5)
    y0, k = 1.35, 0.036
    for x0, name, color in ((0.9, "what the cards say", GREY), (7.7, "with the floors", MANY)):
        words(c, x0 + 2.6, 5.95, name, color=color if color == MANY else "ink")
        c.segment((x0 - 0.1, y0), (x0 + 5.3, y0), width=0.9)
        for i, (t, n) in enumerate(SET):
            assert round(200 * share_hd(k_hd(t))) == n
            v, x = n if color == MANY else 100, x0 + 0.1 + 1.33 * i
            rect(c, x, y0, x + 0.95, y0 + k * v, color=color, fill=color, k=0.6, width=0.9)
            words(c, x + 0.475, y0 + k * v - 0.3, str(v), color=color if color == MANY else "ink")
            words(c, x + 0.475, y0 - 0.35, f"{t} K", size=SMALL)
    c.segment((7.6, y0 + 100 * k), (13.0, y0 + 100 * k), color=GREY, width=0.7, dash="dashed")
    c.segment((6.75, 0.8), (6.75, 6.1), color=GREY, width=0.5)
    words(c, 6.75, 0.35, "HD among 200 molecules of a gas with as many H as D", size=SMALL, color=GREY)
