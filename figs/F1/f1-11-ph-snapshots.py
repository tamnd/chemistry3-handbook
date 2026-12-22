"""F1, Chapter 11, fig:cha-ph-snapshots. Fifty simulated pictures in two volumes, each turned into a pH."""

import random
import statistics

from _f1_11 import HEAVY, IONS, LIGHT, MARK
from _f1_11b import draw, ph

from chb.figlib import FULL, figure
from chb.figlib import physics as pl

RNG = random.Random(11)
SMALL = [ph(draw(RNG, IONS), 1.5e-15) for _ in range(50)]
LARGE = [ph(draw(RNG, 100 * IONS), 1.5e-13) for _ in range(50)]


@figure("f1-11-ph-snapshots", size=(FULL, 2.4), aspect="auto", panels=2, share=False, kind="graph",
        alt="Two graphs of a pH over the number of the picture, from 1 to 50. For 1.5 femtolitres the points jump between about 7.3 and 7.7. For "
            "150 femtolitres they lie on a line at 7.50, and the jumps are hardly seen.")
def ph_snapshots(*panels):
    want = (0.081, 0.0081)                                              # 0.434 times the relative spread
    for c, values, color, words, w in zip(panels, (SMALL, LARGE), (HEAVY, LIGHT), ("1.5 fL", "150 fL"), want, strict=True):
        assert abs(statistics.mean(values) - 7.5) < 4 * w / 50 ** 0.5 + w / 5 and 0.7 * w < statistics.stdev(values) < 1.35 * w
        c.caption = words
        pl.plot_frame(c, 0, 51, 7.2, 7.8, x=r"\text{picture}", y=r"\text{pH}", xticks=(0, 10, 20, 30, 40, 50), yticks=(7.2, 7.4, 7.6, 7.8))
        assert 7.2 < min(values) and max(values) < 7.8
        c.segment((0, 7.5), (51, 7.5), color=MARK, width=0.9, dash="dashed")
        c.path([(i + 1, v) for i, v in enumerate(values)], color=color, width=0.6)
        c.points([(i + 1, v) for i, v in enumerate(values)], color=color, r=1.6)
