"""F3, Chapter 5, fig:bud-lab-three-views. One millimetre too much water in the jug, seen in three ways."""

from random import Random

from _f3_05 import MEAN, MILLIMETRE, READ

from chb.figlib import FULL, figure, tint
from chb.figlib import chem as ch

MORE = MILLIMETRE * 0.998
assert f"{MORE:.1f} {100 * MILLIMETRE / 500:.1f}" == "7.8 1.6"


@figure("f3-05-lab-three-views", size=(FULL, 2.4), panels=3, cols=3, kind="three-views",
        alt="Three pictures. What you see: a jug whose water stands a little above the mark, with a red slice on top. What the particles do: rows of "
            "dots, and one more row of red dots at the surface. What the symbols say: the density is the display minus the jug, over V; the first has "
            "become larger, and V is still 500 millilitres.")
def lab_three_views(cs):
    see, crowd, says = ch.three_views(*cs)
    see.polygon([(2.6, 1.2), (7.0, 1.2), (7.0, 4.6), (2.6, 4.6)], color=None, fill=tint(READ, 0.6))
    see.polygon([(2.6, 4.6), (7.0, 4.6), (7.0, 4.95), (2.6, 4.95)], color=None, fill=MEAN)
    see.path([(2.2, 6.4), (2.6, 6.0), (2.6, 1.2), (7.0, 1.2), (7.0, 6.2)], width=1.1)
    see.path([(7.0, 5.6), (8.1, 5.3), (8.1, 2.8), (7.0, 2.5)], width=1.1)
    see.segment((1.6, 4.6), (3.5, 4.6), width=1.4)
    see.text((1.4, 4.6), "mark", pos="left", gap=0)
    see.text((4.8, 5.5), "1 mm", color=MEAN)
    r = Random(5)
    for j in range(5):
        for i in range(8):
            crowd.point((1.2 + 1.05 * i + 0.5 * (j % 2) + r.uniform(-0.15, 0.15), 1.6 + 0.98 * j + r.uniform(-0.12, 0.12)),
                        color=MEAN if j == 4 else READ, r=3.6)
    crowd.text((5, 6.7), "a little more of the same", color=MEAN)
    says.label((5.0, 5.6), r"\rho = \frac{D - J}{V} \times 1.00105", pos="center")
    says.text((5.0, 3.4), "above: 1.6" + r"\% too much", color=MEAN)
    says.text((5.0, 2.2), "below: still 500 mL", color=READ)
