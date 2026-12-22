"""F3, Chapter 6, fig:prp-three-views-difference. The gap between two masses of a globe, seen in three ways."""

from random import Random

from _f3_06 import GAP, MEAN, READ, SPREAD, TODAY, U_GAP

from chb.figlib import FULL, figure, tint
from chb.figlib import chem as ch

assert f"{100 / TODAY:.0f}" == "85"


@figure("f3-06-three-views-difference", size=(FULL, 2.4), panels=3, cols=3, kind="three-views",
        alt="Three pictures. What you see: two glass globes with 2.3102 and 2.2995 grams. What the particles do: two boxes full of pairs of dots, and "
            "in the first one single larger red dot. What the symbols say: the first mass minus the second is 0.0107 grams, and the square of its "
            "doubt is the sum of the two squares.")
def three_views_difference(cs):
    see, crowd, says = ch.three_views(*cs)
    for x, m, colour in ((2.8, "2.3102 g", READ), (7.2, "2.2995 g", MEAN)):
        see.circle((x, 5.2), 1.6, width=1.1, fill=tint(colour, 0.85))
        see.polygon([(x - 0.18, 6.7), (x + 0.18, 6.7), (x + 0.18, 7.7), (x - 0.18, 7.7)], width=0.8, fill="white")
        see.segment((x - 0.45, 7.2), (x + 0.45, 7.2), width=2.0)
        see.text((x, 2.7), m, color=colour)
    r = Random(3)
    for x0, extra in ((0.5, True), (5.3, False)):
        crowd.polygon([(x0, 2.0), (x0 + 4.2, 2.0), (x0 + 4.2, 7.6), (x0, 7.6)], width=0.8)
        for i in range(4):
            for j in range(5):
                x, y = x0 + 0.6 + 1.0 * i + r.uniform(-0.1, 0.1), 2.6 + 1.1 * j + r.uniform(-0.15, 0.15)
                if extra and (i, j) == (2, 2):
                    crowd.point((x, y), color=MEAN, r=4.4)
                    continue
                turn = r.choice(((0.17, 0), (0.12, 0.12), (0, 0.17), (0.12, -0.12)))
                for s in (-1, 1):
                    crowd.point((x + s * turn[0], y + s * turn[1]), color=READ, r=2.6)
    crowd.text((2.6, 1.3), "air", color=READ)
    crowd.text((7.4, 1.3), "compounds", color=MEAN)
    says.label((5.0, 7.0), r"\Delta = m_1 - m_2", pos="center")
    says.text((5.0, 5.7), f"{GAP:.4f} g")
    says.label((5.0, 3.9), r"u(\Delta)^2 = u(m_1)^2 + u(m_2)^2", pos="center")
    says.text((5.0, 2.5), f"± {U_GAP:.4f} g", color=SPREAD)
