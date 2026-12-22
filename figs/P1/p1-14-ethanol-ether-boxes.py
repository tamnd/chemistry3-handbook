"""P1, Chapter 14, fig:sti-ethanol-ether-boxes. Ten molecules of ethanol in chains, and ten of dimethyl ether without one bond."""

import math

from _p1_14 import pull

from chb.figlib import FULL, figure
from chb.figlib import chem as ch
from chb.figlib import elements

COLOURS = "real"
STEP, GREY = 2.05, "#C9CED4"


def group(c, p):
    c.circle(p, 0.66, fill=GREY, width=0.8)


def bent(c, x, y, turn):
    """Dimethyl ether with its oxygen at (x, y)."""
    for s in (-1, 1):
        a = math.radians(turn + 56 * s)
        group(c, (x + 0.92 * math.cos(a), y + 0.92 * math.sin(a)))
    elements.atom(c, (x, y), "O", r=0.5, show="none")


@figure("p1-14-ethanol-ether-boxes", size=(FULL, 2.7), panels=2, kind="drawing",
        alt="Two boxes with ten molecules each. Left, ethanol: the oxygen atoms stand in two rows, and each hydrogen between "
            "them is joined to the next oxygen by a dashed line. Right, dimethyl ether: each oxygen sits between two grey "
            "groups, and no dashed line joins the molecules.")
def boxes(ethanol, ether):
    for c, words in ((ethanol, "ethanol, 78.5 °C"), (ether, "dimethyl ether, −24.8 °C")):
        ch.box(c, -1.35, -0.95, 10.3, 9.3)
        c.caption = words
    for y in (2.0, 6.35):
        spots = [(k * STEP, y + (0.22 if k % 2 else -0.22)) for k in range(5)]
        for k, (x, v) in enumerate(spots):
            up = 1 if k % 2 else -1
            group(ethanol, (x + 0.45, v + 1.72 * up))
            group(ethanol, (x - 0.15, v + 0.92 * up))
            a = math.atan2(-0.44 * up, STEP)
            h = (x + 0.66 * math.cos(a), v + 0.66 * math.sin(a))
            if k < 4:
                pull(ethanol, (h[0] + 0.3 * math.cos(a), h[1] + 0.3 * math.sin(a)),
                     (x + (STEP - 0.5) * math.cos(a), v + (STEP - 0.5) * math.sin(a)), width=1.8)
            elements.atom(ethanol, h, "H", r=0.28, show="none")
            elements.atom(ethanol, (x, v), "O", r=0.5, show="none")
    for x, y, turn in ((0.1, 0.55, 40), (3.3, 0.6, 95), (6.2, 1.1, 10), (9.0, 1.5, 130), (0.6, 3.6, 150), (3.4, 4.3, 20),
                       (6.3, 4.2, 100), (8.9, 5.0, 170), (1.3, 7.2, 60), (5.2, 7.5, 185)):
        bent(ether, x, y, turn)
