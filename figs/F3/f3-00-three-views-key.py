"""F3, How to use this book, fig:f3-three-views-key. The fills of a syringe in the three views and with the crowd of readings.

The forty masses are simulated with a fixed start: a mean of 9.98 g and a standard deviation of 0.10 g, as in Chapter 3."""

from random import Random

from _f3_04 import kitchen_scale
from _f3_05 import MEAN, READ, SPREAD, cup, syringe

from chb.figlib import FULL, figure, style
from chb.figlib import chem as ch

_g = Random(4)
FILLS = [_g.gauss(9.98, 0.10) for _ in range(40)]
_m = sum(FILLS) / 40
_s = (sum((v - _m) ** 2 for v in FILLS) / 39) ** 0.5
W, H = 16.0, 9.6


@figure("f3-00-three-views-key", size=(FULL, 3.6), panels=4, cols=2, kind="three-views",
        alt="Water from a syringe in four pictures. What you see: a syringe over a cup on a scale. What the particles do: dots that stand close "
            "together, without order. What the crowd does: a heap of forty simulated dots, one for each fill, with one marked. What the symbols say: "
            "the mean, the standard deviation, and the standard uncertainty as s over the root of N.")
def key(cs):
    see, do, crowd, says = cs
    ch.three_views(see, do, says, height=H, frame=False)
    crowd.caption = "what the crowd does"
    for c in cs:
        c.view(0, W, 0, H)
        c.path([(0, 0), (W, 0), (W, H), (0, H)], color="light", width=style.AXIS, closed=True, layer=0)
    top = kitchen_scale(see, 8, 1.5, "10.1 g", w=7.4)
    cup(see, 8, top + 0.05, 3.2, 2.0, 0.6)
    syringe(see, 8, 6.0, -1, 0, k=0.36)
    r = Random(8)
    for j in range(6):
        for i in range(11):
            do.point((1.7 + 1.2 * i + 0.5 * (j % 2) + r.uniform(-0.2, 0.2), 1.9 + 1.25 * j + r.uniform(-0.2, 0.2)), color=READ, r=4.6)
    piles = {}
    crowd.segment((1, 1.7), (15, 1.7), width=0.7)
    for k, v in enumerate(FILLS):
        b = round((v - 9.98) / 0.05)
        piles[b] = piles.get(b, 0) + 1
        crowd.point((8 + 1.3 * b, 1.45 + 0.68 * piles[b]), color=MEAN if k == 5 else READ, r=3.4 if k == 5 else 2.6)
    assert max(piles.values()) <= 10 and max(abs(b) for b in piles) <= 5, piles
    says.label((8, 8.0), r"\bar{x} = \frac{x_1 + x_2 + \cdots + x_N}{N}", pos="center")
    says.text((8, 5.9), "$s$: how wide the heap is", pos="center", color=SPREAD)
    says.label((8, 3.5), r"u(\bar{x}) = \frac{s}{\sqrt{N}}", pos="center", color=MEAN)
    for c, words in ((see, "a camera can show it"), (do, "drawn, far too large"), (crowd, "forty fills, simulated"), (says, "you can calculate with it")):
        c.text((8, 0.7), words, size="small", color="muted")
