"""F2, Chapter 4, fig:wei-ten-marks. The ten pours as dots on a line of grams, with their middle and the 100 of the jug."""

from collections import Counter

from _f2_04 import PUSH, WATER
from _f2_04_pours import MEAN, POURS

from chb.figlib import WIDE, figure


@figure("f2-04-ten-marks-on-a-line", size=(WIDE, 1.5), kind="graph", aspect="auto",
        alt="A line of masses from 92 to 104 grams with ten dots, from 93 to 101. A triangle under the line marks their "
            "middle at 97.2 grams. A dashed line stands at 99.8 grams, the mass of 100 millilitres of water, to the right of the middle.")
def ten_marks(c):
    c.number_line(92, 104, 1, every=2, arrows="", over=0.3)
    for g, n in Counter(POURS).items():
        for k in range(n):
            c.point((g, 0.16 + 0.2 * k), color=WATER, r=2.8)
    c.path([(99.8, 0), (99.8, 0.85)], color=PUSH, width=1.0, dash="dashed")
    c.text((99.8, 0.88), "100 mL of water", pos="above", color=PUSH, gap=2)
    c.polygon([(MEAN, -0.34), (MEAN - 0.18, -0.52), (MEAN + 0.18, -0.52)], fill="ink", width=0.3)
    c.text((MEAN, -0.55), "middle of the ten, 97.2 g", pos="below", gap=2)
    c.text((104.3, 0), "g", pos="right", gap=3)
