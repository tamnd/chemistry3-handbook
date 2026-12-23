"""S1, Chapter 9, fig:grn-pour-three. Water, sand and sugar leave a jug. All three pour, and only the water lies flat."""

from _s1 import CM, Art, page, strip
from _s1_09 import arm, heap, jug_of, pool, stream, tray

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("s1-09-pour-three", size=(FULL, 2.75), kind="drawing",
        alt="Three pictures. In each one the hand of the grandfather tips a clear jug over a tray. Water runs out and lies flat on the tray. Sand runs out "
            "and makes a heap. Sugar runs out and makes a heap.")
def pour_three(c):
    page(c, FULL, 2.75)
    for b, what in zip(strip(c, 3, FULL, 2.75), ("water", "sand", "sugar"), strict=True):
        x0, _, x1, y1 = b
        x = x0 + 1.75
        Art(c).word(((x0 + x1) / 2, 0.55), what)
        t = Art(c, (x + 0.3, 1.85), 1.78)
        tray(t)
        top = 1.85
        if what == "water":
            pool(t, 0.68)
        else:
            top = 1.65 + heap(Art(c, (x + 0.1, 1.65)), what, 1.2, seed=len(what))
        a = Art(c, (0, 0), 0.72, turn=68, flip=True)
        a.at = (x + 0.05, 4.55) - a.T((1.0, 2.3))[0]
        stream(c, (x + 0.05, 4.52), (x + 0.1, top), what)
        jug_of(a, what)
        arm(c, b, (x1 + 0.6, y1 - 0.4), a.T((-1.22, 1.3))[0])
