"""O3, Chapter 3: distance of hydrogens."""

from _o3_03 import distances
from _o3_03_draw import FULL, page, axes, EMPTY_INK, FULL_INK, np, words, figure


@figure("o3-03-distance-of-hydrogens", size=(FULL, 2.5), aspect="auto", kind="graph",
        alt="The shortest distance between hydrogen atoms of the two ends against the angle from 0 to 120 degrees. It rises "
            "from 2.32 angstroms on top to 2.53 at 60 degrees and falls again. A dashed line stands at 2.40, which the curve "
            "crosses at 36 degrees, and one at 2.18, far below the curve.")
def distance_of_hydrogens(c):
    page(c, FULL, 2.5)
    at = axes(c, (1.5, 12.9, 1.15, 5.7), (0, 120), (2.1, 2.6), [0, 20, 40, 60, 80, 100, 120], [2.1, 2.2, 2.3, 2.4, 2.5, 2.6], "angle, degrees", "shortest distance, Å", ywords=["2.1", "2.2", "2.3", "2.4", "2.5", "2.6"])
    for v, text in ((2.40, "twice 1.20 Å: here two balls touch"), (2.18, "twice 1.09 Å, the newer radius")):
        c.segment(at(0, v), at(120, v), color=EMPTY_INK, width=0.9, dash="dashed")
        words(c, at(60, 0)[0], at(0, v)[1] - 0.24, text, EMPTY_INK)
    t = np.linspace(0, 120, 121)
    c.path([at(u, distances(u)[0]) for u in t], color=FULL_INK, width=1.7)
    words(c, at(4, 0)[0], at(0, 2.29)[1] - 0.05, "2.32 on top", FULL_INK, pos="right")
    words(c, at(60, 0)[0], at(0, 2.565)[1], "2.53 in the gaps", FULL_INK)
