"""P2, Chapter 12, fig:cor-water-split. Two tubes over two metals: hydrogen and oxygen, two volumes to one."""

from _p2_12 import WATER
from _p2_12_push import moving, source, tank

from chb.figlib import BACK, WIDE, figure, tint
from chb.figlib import elements as el
from chb.figlib import physics as ph


def tube(c, x, gas, colour, seed):
    """A tube that is open below, with the gas at its top."""
    import random
    y0, y1, w = 0.9, 5.2, 0.5
    c.path([(x - w, y0), (x + w, y0), (x + w, y1 - gas), (x - w, y1 - gas)], closed=True, color=None, fill=tint(WATER, 0.72),
           layer=BACK)
    c.path([(x - w, y0), (x - w, y1), (x + w, y1), (x + w, y0)], width=1.1)
    c.segment((x - w, y1 - gas), (x + w, y1 - gas), color="muted", width=0.6)
    c.path([(x - 0.13, 0.5), (x + 0.13, 0.5), (x + 0.13, 1.9), (x - 0.13, 1.9)], closed=True, width=0.6, fill="#B9BDC2")
    ph.wire(c, [(x, 0.5), (x, -1.1)])
    rnd = random.Random(seed)
    for _ in range(int(11 * gas)):
        c.circle((x + rnd.uniform(-0.36, 0.36), rnd.uniform(2.0, y1 - gas - 0.1)), rnd.uniform(0.04, 0.08), n=12, width=0.5,
                 color=colour)


@figure("p2-12-water-split", size=(WIDE, 3.4), kind="apparatus",
        alt="A dish with water and sodium sulfate, and two tubes that stand in it upside down over two strips of platinum. "
            "The strips are joined to a battery below. The gas at the top of the left tube, over the minus side, is "
            "hydrogen and has twice the volume of the oxygen in the right tube.")
def split(c):
    tank(c, 0, 0, 6.4, 2.6)
    a, b, y = 1.7, 4.7, -1.1
    tube(c, a, 2.0, "ink", 2)
    tube(c, b, 1.0, "ink", 3)
    source(c, (a + b) / 2, y, 0.45)
    ph.wire(c, [(a, y), ((a + b) / 2 - 0.45, y)])
    ph.wire(c, [((a + b) / 2 + 0.45, y), (b, y)])
    moving(c, 2.65, 1.85, y, n=1, side=-1)
    moving(c, 4.55, 3.75, y, n=1, side=-1)
    for d in (-0.13, 0.13):
        el.atom(c, (a + d, 4.4), "H", r=0.18, show="none")
        el.atom(c, (b + d * 1.2, 4.75), "O", r=0.2, show="none")
    c.text((a - 0.75, 4.3), "hydrogen, 2 volumes", pos="left", gap=0)
    c.text((b + 0.75, 4.7), "oxygen, 1 volume", pos="right", gap=0)
    c.text((6.7, 1.3), "water with sodium sulfate", pos="right", gap=0)
    c.text((a - 0.3, -0.75), "cathode", pos="left", gap=0)
    c.text((b + 0.3, -0.75), "anode", pos="right", gap=0)
