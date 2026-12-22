"""P2, Chapter 8, fig:pro-split-against-dilution. The part of ethanoic acid that is split, against its concentration."""

import math

from _p2_08 import KA, part_split

from chb.figlib import FULL, figure
from chb.figlib import physics as pl

# half of it is split when h = Ka, and then c = 2 Ka, but for the ions of the water
assert abs(part_split(2 * KA) - 0.5) < 1e-3


@figure("p2-08-split-against-dilution", size=(0.85 * FULL, 2.6), kind="graph", aspect="auto",
        alt="The part of ethanoic acid that is split, in percent, against the concentration from 1 mole in a litre at the "
            "left to one millionth at the right. It stays near 0 at first, is 12 percent at 0.001, 34 percent at 0.0001, "
            "71 percent at 0.00001 and 95 percent at 0.000001.")
def split_against_dilution(c):
    pl.plot_frame(c, 0, 6, 0, 100, x="c", xunit="mol/L", y="\\text{part split}", yunit="\\%", xticks=range(7),
                  xticklabels=["1"] + [f"10^{{-{k}}}" for k in range(1, 7)], yticks=(0, 25, 50, 75, 100))
    c.curve([(k / 20, 100 * part_split(10 ** (-k / 20))) for k in range(121)], color="accent", width=1.6)
    for conc, words, pos in ((0.10, "1.3\\,\\%", "above"), (0.0010, "12\\,\\%", "above left"), (1e-4, "34\\,\\%", "above left"),
                             (1e-5, "71\\,\\%", "above left"), (1e-6, "95\\,\\%", "above left")):
        p = (-math.log10(conc), 100 * part_split(conc))
        c.point(p, color="ink", r=2.6)
        c.text(p, words, pos=pos, tick=True, gap=3)
