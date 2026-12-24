"""P6, Chapter 6, fig:oph-check-warm. Check question: two streams of cold para hydrogen that become warm."""

from _p6_06 import FACTOR, FULL, GREY, SMALL, STORE, arrow, card, electron, h2, page, rect, words

from chb.figlib import figure


@figure("p6-06-check-warm-storage", size=(FULL, 2.6), kind="drawing",
        alt="Two streams from left to right. At the left para hydrogen of 20 kelvin comes in. In the upper stream a surface with unpaired "
            "electrons lies along the way, in the lower one there is a bare wall. At the right both are at 298 kelvin, and a "
            "question mark stands for the kinds.")
def f(c):
    page(c, FULL, 2.6)
    for y, name, fast in ((4.35, "with unpaired electrons", True), (1.35, "without", False)):
        rect(c, 3.2, y - 0.75, 10.0, y - 0.45, color=STORE, fill=STORE, k=0.7, width=0.8)
        if fast:
            for i in range(8):
                electron(c, 3.65 + 0.84 * i, y - 0.45, h=0.45)
        words(c, 6.6, y - 1.1, name, size=SMALL, color=FACTOR if fast else GREY)
        for i in range(3):
            h2(c, 0.75 + 0.85 * i, y + 0.35 + 0.3 * (i % 2), False, turn=25 + 60 * i, r=0.2, arrows=False)
        words(c, 1.6, y - 0.6, "para, 20 K", size=SMALL)
        arrow(c, (3.2, y + 0.55), (10.0, y + 0.55), color=STORE, width=1.8)
        words(c, 6.6, y + 0.9, "slowly warmer", size=SMALL, color=STORE)
        card(c, 10.4, y - 0.2, 12.9, y + 0.9, ["298 K", "kinds: ?"], color=STORE)
