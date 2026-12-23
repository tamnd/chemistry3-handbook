"""E1, Chapter 2, fig:hai-summary. The chapter on one page: what goes off, what stays on, what holds the shape."""

from _e1 import MINUS, PLUS, page, water
from _e1_02 import FILL, HAIR, INSIDE, STRUT, bridge, ground, tint
from _e1_tails import coat, on_solid

from chb.figlib import FULL, figure


@figure("e1-02-summary-off-and-on", size=(FULL, 3.35), kind="drawing",
        alt="Three rows. Off: minus heads round a drop of fat, and the rinse takes both. On: plus heads on the hair with a coat of tails, and some of them stay. Holds: two "
            "chains with hydrogen bonds, which water opens, and with a sulfur bridge, which water does not open.")
def summary(c):
    page(c, FULL, 3.35)
    for k, (word, colour, one, two) in enumerate((("off", MINUS, "shampoo: a minus on the head", "The rinse takes it, with the fat."), ("on", PLUS, "conditioner: a plus on the head", "A layer stays when the water goes."),
                                                  ("holds", HAIR, "bonds between the chains", "Water opens the bars, not the bridge."))):
        y = 5.8 - 2.75 * k
        c.rounded_rect(0.15, y, 13.3, y + 2.5, 0.12, color=None, fill=tint(colour, 0.92), layer=FILL)
        c.text((0.95, y + 1.25), STRUT + word, color=colour)
        x0, x1 = 1.9, 6.6
        if k < 2:
            water(c, x0, y + 0.15, x1, y + 2.35, skin=False)
            ground(c, x0, x1, y + 0.15, y + 0.5, step=0.94, lift=0.08, plate=0.08)
        if k == 0:
            coat(c, (x0 + 2.3, y + 1.5), 0.36, 8, length=0.3, r=0.11, bend=10)
            c.arrow((x0 + 3.1, y + 1.55), (x0 + 4.1, y + 1.85), color="ink", width=1.4)
        elif k == 1:
            on_solid(c, x0 + 0.05, x1 - 0.05, y + 0.61, 13, length=0.8, r=0.14, bend=6)
        else:
            for v in (0.55, 1.95):
                c.path([(x0, y + v), (x1, y + v)], color=HAIR, width=7)
                c.path([(x0, y + v), (x1, y + v)], color=INSIDE, width=5)
            for u in (0.5, 1.1, 1.7, 3.6, 4.2):
                c.path([(x0 + u, y + 0.75), (x0 + u, y + 1.75)], color="ink", width=2.4)
            bridge(c, (x0 + 2.65, y + 0.66), (x0 + 2.65, y + 1.84), r=0.16, width=2.6)
        c.text((7.0, y + 1.55), STRUT + one, pos="right", gap=0)
        c.text((7.0, y + 0.95), STRUT + two, pos="right", gap=0, color="mutedtext")
