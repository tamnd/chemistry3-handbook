"""P7, Chapter 10, fig:duk-three-views-peak. The moment of the peak in three views."""

from _p7 import METAL, OXIDIZED, REDUCED, STRUT, liquid, plate, tint, vessel
from _p7_10 import MARK, crowd, duck, moment, profile

from chb.figlib import FULL, figure
from chb.figlib import particles as pt

CURVE, N = duck()
K = moment(CURVE, N, 28.5)
XS = [1.5 * k for k in range(61)]
NEAR = [1 - profile(K, 1e-6 * x) for x in XS]
SLOPE = 1e-6 / 22.6e-6 * 0.75


@figure("p7-10-three-views-peak", size=(FULL, 2.3), panels=3, kind="three-views",
        alt="Three views of the peak. What you see: a rod with a small disc in a clear liquid, nothing happens. What the particles do: beside the metal most dots have become open rings, products, and farther out all are "
            "filled dots, partners. What the symbols say: the concentration of the partner climbs from a quarter at the metal to the full one, with a dashed steep tangent.")
def peak(see, do, symbols):
    pt.three_views(see, do, symbols, height=9.4)
    liquid(see, 1.6, 1.2, 8.4, 5.6)
    see.path([(4.2, 2.6), (5.8, 2.6), (5.8, 8.2), (4.2, 8.2)], closed=True, color="ink", width=0.9, fill="white")
    see.path([(4.6, 2.6), (5.4, 2.6), (5.4, 2.95), (4.6, 2.95)], closed=True, color="ink", width=0.7, fill=METAL)
    vessel(see, 1.6, 1.2, 8.4, 6.6)
    see.text((5.0, 0.55), STRUT + "nothing to see", pos="center")

    plate(do, 0.6, 1.2, 1.7, 8.6, METAL)
    do.path([(1.7, 1.2), (9.4, 1.2), (9.4, 8.6), (1.7, 8.6)], closed=True, color=None, fill=tint("#1F6FB8", 0.88))
    spots = crowd(46, 2.1, 1.6, 9.1, 8.3, 0.82, 5, lambda p: 1)
    rank = sorted(range(len(spots)), key=lambda k: spots[k][0])
    due = 0.3
    for k in rank:
        x, y = spots[k]
        far = (x - 1.7) / 7.7 * 90
        gone = profile(K, 1e-6 * far)
        due += gone
        product = due >= 1
        due -= product
        do.circle((x, y), 0.27, color=OXIDIZED if product else REDUCED, width=1.2, fill="white" if product else REDUCED, layer=MARK)
    do.text((5.0, 0.55), STRUT + "rings: products", pos="center")

    box = (1.9, 2.4, 9.1, 8.0)

    def at(x, y):
        return box[0] + (box[2] - box[0]) * x / 90, box[1] + (box[3] - box[1]) * y
    symbols.arrow(at(0, 0), (9.5, 2.4), width=0.8)
    symbols.arrow(at(0, 0), (1.9, 8.8), width=0.8)
    symbols.segment(at(0, 1), at(90, 1), color="muted", width=0.7, dash="dotted")
    symbols.path([at(x, y) for x, y in zip(XS, NEAR, strict=True)], color="accent", width=2.0)
    symbols.segment(at(0, NEAR[0]), at((1 - NEAR[0]) / SLOPE, 1), color="ink", width=1.2, dash="dashed")
    symbols.label((1.7, 8.0), "c^*", pos="left", gap=2)
    symbols.text((5.4, 1.75), STRUT + "distance", pos="center")
    symbols.text((5.0, 0.55), r"\strut steep slope at the metal", pos="center")
