"""T2, Chapter 1, fig:stw-problem-ink-in-a-river. A river from above with ink from one bank, and the two directions of the question."""

from _t2 import MOLECULES, SUGAR, WATER, hatch, tint, words
from _t2_01 import BACK, math, page, rect

from chb.figlib import FULL, figure


@figure("t2-01-problem-ink-in-a-river", size=(FULL, 2.4), kind="drawing",
        alt="A river from above, 50 metres wide, with long arrows of the flow. At one bank ink runs in and makes a thin band that "
            "goes along with the water. An arrow with a question mark points across the river.")
def views(c):
    page(c, FULL, 2.4)
    rect(c, 0.6, 1.4, 12.9, 4.9, colour=None, fill=WATER, k=0.86, width=0, layer=BACK)
    hatch(c, 0.6, 4.9, 12.9, 5.3)
    hatch(c, 0.6, 1.0, 12.9, 1.4)
    for y in (2.6, 3.4, 4.2):
        c.arrow((5.2, y), (8.6, y), color=WATER, width=1.4)
    words(c, 8.8, 3.4, "1 m/s", pos="right", colour=WATER)
    c.polygon([(1.9, 1.4)] + [(1.9 + 0.55 * k, 1.42 + 0.13 * math.sqrt(k)) for k in range(21)] + [(12.9, 1.4)], fill=tint(SUGAR, 0.25),
            color=SUGAR, width=0.6)
    c.arrow((1.9, 0.55), (1.9, 1.35), color=SUGAR, width=2.0)
    words(c, 2.1, 0.6, "ink", pos="right", colour=SUGAR)
    c.arrow((3.4, 2.0), (3.4, 4.8), color=MOLECULES, width=1.6)
    words(c, 3.55, 3.75, "across?", pos="right", colour=MOLECULES)
    c.arrow((11.9, 1.4), (11.9, 4.9), color="ink", width=0.9, both=True)
    words(c, 11.75, 3.4, "50 m", pos="left")
    words(c, 12.9, 0.55, "seen from above", pos="left", colour="mutedtext")
