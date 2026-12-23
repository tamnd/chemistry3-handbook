"""O1, Chapter 8, fig:sub-problem-three. Three drawings of one exchange, two of them wrong, for a problem."""

from _o1 import bent
from _o1_08 import IN, OUT, page, tint, way, words
from _o1_08_hands import centre, pair

from chb.figlib import FULL, figure


@figure("o1-08-problem-three-exchanges", size=(FULL, 3.6), kind="drawing",
        alt="Three rows with the same start: a hydroxide ion on the left, and a carbon atom with bromine on the right, CH3 above, C2H5 on a bold bond and H on a hatched one. A: two arrows, from the "
            "pair of oxygen to carbon and from the C-Br bond to bromine. In the product OH stands on the right, and the other groups are as before. B: the same two arrows. In the product OH stands on the left "
            "and the other groups point to the right. C: one arrow only, from oxygen to carbon. In the product OH is on the left and Br is still on the right.")
def three(c):
    page(c, FULL, 3.6)
    for letter, y in zip("ABC", (7.65, 4.65, 1.65), strict=True):
        words(c, 0.2, y + 0.95, letter, "accent", "right")
        o, end, away = centre(c, 3.9, y)
        n = away + [-0.75, 0]
        words(c, *n, r"$\mathrm{HO^-}$", IN)
        pair(c, n[0] + 0.5, n[1])
        bent(c, n + [0.58, 0.05], o + [-0.17, 0.05], rise=0.2, colour=IN)
        if letter != "C":
            bent(c, (o + end) / 2 + [0.05, 0.07], end + [0.3, 0.25], rise=0.35, colour=OUT)
        way(c, 6.3, y, 0.95)
        if letter == "A":
            centre(c, 9.4, y, goes="OH", colour=IN)
        elif letter == "B":
            centre(c, 9.7, y, side=-1, goes="HO", colour=IN)
        else:
            centre(c, 9.7, y, also="HO")
        if letter != "C":
            words(c, 12.3, y, r"$+\ \mathrm{Br^-}$", OUT)
            c.segment((0.2, y - 1.5), (13.2, y - 1.5), color=tint("ink", 0.75), width=0.6)
