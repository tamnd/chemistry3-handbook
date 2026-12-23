"""B1, Chapter 6, fig:hbn-summary. The four steps of the chapter: the seat, the curve, the switch, the guests that move the curve."""

from _b1 import page
from _b1_06 import BLOOD, P50, curve, four, frame, side, words
from chb.figlib import FULL, figure

H = 2.05


@figure("b1-06-summary-carrier", size=(FULL, H), kind="story",
        alt="Four panels in a row. One: a ring from the side with iron, a histidine below and oxygen above. Two: a binding curve like a lying S. Three: a molecule of four empty square seats and one of four taken round seats, with a double arrow. Four: the S curve and a second one to its right, with an arrow and the words acid, carbon dioxide, BPG, warmth.")
def f(c):
    page(c, FULL, H)
    for k, name in enumerate(("the seat", "the curve", "the switch", "other guests")):
        words(c, (1.7 + 3.36 * k, 4.85), name, "center", "ink")
        if k:
            c.arrow((3.36 * k - 0.17, 4.85), (3.36 * k + 0.25, 4.85), color="muted", width=1.0)
    side(c, 1.7, 2.6, 0.95, True)
    f = frame(c, 3.95, 1.0, 2.5, 3.0, xticks=(), words=False)
    curve(c, f)
    words(c, (5.2, 0.45), "pressure", "center")
    four(c, 7.55, 2.5, 0.62, 0, False)
    four(c, 9.6, 2.5, 0.62, 4, True)
    c.arrow((8.28, 2.5), (8.87, 2.5), both=True, width=1.1)
    words(c, (7.55, 1.4), "T", "center", "ink")
    words(c, (9.6, 1.4), "R", "center", "ink")
    f = frame(c, 10.65, 1.0, 2.5, 3.0, xticks=(), words=False)
    curve(c, f, colour="light")
    curve(c, f, half=1.45 * P50, colour=BLOOD)
    c.arrow(f(3.7, 0.5), f(5.0, 0.5), color="ink", width=1.0)
    for y, name in ((0.36, "acid"), (0.21, r"$\mathrm{CO_2}$, BPG"), (0.06, "warmth")):
        words(c, f(13.9, y + 0.03), name, "left")
