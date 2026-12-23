"""E1, Chapter 11, fig:led-ions-in-layers. Graphite and cobalt oxide from the side, with lithium ions between their sheets."""

from _e1 import page
from _e1_11 import CARBON, OXIDE, OXYGEN, lithium, words

from chb.figlib import FULL, figure, tint


@figure("e1-11-ions-in-layers", size=(FULL, 2.3), kind="particles",
        alt="Two solids from the side. Left: four flat sheets of grey carbon balls with purple lithium ions between them. Right: three sheets, each a "
            "row of teal cobalt balls with a row of red oxygen balls above and below, and lithium ions between the sheets.")
def layers(c):
    page(c, FULL, 2.3)
    words(c, 3.0, 5.5, "carbon side: sheets of carbon")
    for k in range(4):
        y = 1.25 + 1.15 * k
        c.segment((0.4, y), (5.6, y), color=CARBON, width=1.0)
        for i in range(17):
            c.circle((0.4 + 0.325 * i, y), 0.125, fill=tint(CARBON, 0.3), color=CARBON, width=0.5)
        if k < 3:
            for i in range(5):
                lithium(c, (0.85 + 1.0 * i + 0.16 * (k % 2), y + 0.575), 0.2)
    words(c, 3.0, 0.5, "one room for six atoms of carbon")
    words(c, 10.2, 5.5, "oxide side: cobalt and oxygen")
    for k in range(3):
        y = 1.45 + 1.55 * k
        for i in range(12):
            x = 7.65 + 0.46 * i
            c.circle((x, y), 0.15, fill=tint(OXIDE, 0.2), color=OXIDE, width=0.5)
            for s in (-0.23, 0.23):
                c.circle((x + (0.12 if s > 0 else -0.12), y + s), 0.17, fill=tint(OXYGEN, 0.35), color=OXYGEN, width=0.5)
        if k < 2:
            for i in range(6):
                lithium(c, (7.9 + 0.92 * i, y + 0.775), 0.2)
    lithium(c, (7.75, 0.5), 0.2)
    words(c, 8.05, 0.5, "a lithium ion", pos="right")
