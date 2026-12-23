"""S13, Chapter 8, fig:men-lab-one-solution. The thirty cards in five rows and seven columns, with the three holes."""

from _s13 import page
from _s13_08 import BAD, slip
from _s13_08_deck import DECK, MISSING, PLACE

from chb.figlib import FULL, figure


@figure("s13-08-lab-one-solution", size=(FULL, 3.6), kind="drawing",
        alt="Five rows of seven places. Row by row the card numbers are "
            + "; ".join(", ".join("a hole" if s in MISSING else str(DECK[s].number) for s, q in PLACE.items() if q[0] == r) for r in range(5))
            + ". In each column the oxide is the same.")
def solution(c):
    page(c, FULL, 3.6)
    w, h = 1.68, 1.6
    for s, (r, k) in PLACE.items():
        x, y = 0.45 + 1.82 * k, 7.35 - 1.76 * r
        if s in MISSING:
            slip(c, x, y, "?", w=w, h=h, dash="dashed", width=1.6)
            c.rounded_rect(x, y, x + w, y + h, 0.05, color=BAD, width=1.6, dash="dashed")
        else:
            d = DECK[s]
            slip(c, x, y, s, top=str(d.number), low=d.oxide or d.chloride, w=w, h=h, family=d.family)
