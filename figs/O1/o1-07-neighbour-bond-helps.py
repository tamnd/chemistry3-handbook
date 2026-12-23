"""O1, Chapter 7, fig:hil-neighbour-bond-helps. The ethyl cation from the side: a C-H bond in line with the empty orbital, and one that lies across it."""

import math

from _o1_07 import page, tint

from _o1 import POOR, RICH, bent
from chb.figlib import BACK, FULL, figure
from chb.figlib import physics as ph

COLOURS = "real"


def lobe(x, y, s, wide, high, first=0.2):
    """The outline of a lobe that stands on the atom at (x, y), upwards for s = 1."""
    out = [(x + wide * math.sin(math.pi * u ** 1.35), y + s * (first + high * u)) for u in [k / 40 for k in range(41)]]
    return out + [(2 * x - a, b) for a, b in out[::-1]]


@figure("o1-07-neighbour-bond-helps", size=(FULL, 2.6), kind="orbital",
        alt="Two carbon atoms side by side. Over and under the right one stands the outline of an empty orbital. On the left one a bond to hydrogen stands upwards beside it, "
            "with its cloud of two electrons, and an arrow leads from the cloud to the empty orbital. The bonds of the right carbon atom lie across it.")
def helps(c):
    page(c, FULL, 2.6)
    a, b, y = 4.2, 6.6, 2.9
    for s in (1, -1):
        c.path(lobe(b, y, s, 0.55, 2.2), color=POOR, width=1.0, dash="dashed", closed=True, layer=BACK)
    c.path(lobe(a, y, 1, 0.48, 2.35), color=RICH, width=0.9, closed=True, fill=tint(RICH, 0.8), layer=BACK)
    c.segment((a, y), (a, y + 1.75), color="#6B7280", width=2.6, layer=BACK)
    c.segment((a, y), (b, y), color="#6B7280", width=3.0, layer=BACK)
    for p, q in (((a, y), (a - 1.45, y - 0.95)), ((a, y), (a - 0.75, y - 1.35)), ((b, y), (b + 1.45, y + 0.5)), ((b, y), (b + 1.6, y - 0.5))):
        c.segment(p, q, color="#6B7280", width=2.6, layer=BACK)
        ph.ball(c, q, 0.3, r"\mathrm{H}", color="ink", fill="#F3F4F6", k=0.0)
    ph.ball(c, (a, y + 1.75), 0.3, r"\mathrm{H}", color="ink", fill="#F3F4F6", k=0.0)
    ph.ball(c, (a, y), 0.4, r"\mathrm{C}", color="ink", fill="#9CA3AF", k=0.2)
    ph.ball(c, (b, y), 0.4, r"\mathrm{C}", color="ink", fill="#9CA3AF", k=0.2)
    c.label((b + 0.42, y + 0.5), "+", pos="center", color=POOR)
    bent(c, (a + 0.5, y + 1.35), (b - 0.6, y + 1.5), rise=0.35, colour=RICH)
    c.text((3.4, 5.0), "a C$-$H bond", pos="left", gap=0, color=RICH)
    c.text((3.4, 4.55), "with its pair", pos="left", gap=0, color=RICH)
    c.text((7.4, 5.0), "the empty orbital", pos="right", gap=0, color=POOR)
    c.text((8.7, 3.1), "these two bonds lie", pos="right", gap=0)
    c.text((8.7, 2.68), "across it and give nothing", pos="right", gap=0)
