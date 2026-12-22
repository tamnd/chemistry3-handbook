"""P2, Chapter 9, fig:buf-ratio-fails. The equation of the ratio in very thin and in crowded solutions."""

import math

from _p2_09 import KA, ph_of

from chb.figlib import FULL, figure
from chb.figlib import physics as pl

# Bates and Acree 1943, Table 8, at 25 °C: mol of NaH2PO4 and of Na2HPO4 in a kilogram of water, and the pH
SERIES_A = ((.09079, .08961, 6.634), (.07340, .07245, 6.666), (.05507, .05435, 6.711), (.03726, .03678, 6.766),
            (.03017, .02977, 6.793), (.010491, .010354, 6.921), (.09079, .08915, 6.633), (.07475, .07340, 6.662),
            (.05199, .05105, 6.717), (.03592, .03527, 6.769), (.018456, .018122, 6.854), (.015090, .014818, 6.879),
            (.010151, .009968, 6.923), (.008598, .008442, 6.940), (.005978, .005870, 6.974), (.004213, .004137, 7.003))
PK2 = 7.198
assert len(SERIES_A) == 16 and all(round(PK2 + math.log10(b / a), 2) == 7.19 for a, b, _ in SERIES_A)


def diluted(ratio, log_acid):
    """The exact pH of an ethanoate buffer; log_acid is log10 of the ethanoic acid in mol/L of the recipe."""
    a = 10 ** log_acid
    return ph_of(ratio * a, [((1 + ratio) * a, (KA,))])


assert round(diluted(1, -3) - 4.76, 2) <= 0.02 and round(diluted(1, -5), 2) == 5.27


@figure("p2-09-ratio-fails", size=(FULL, 2.75), panels=2, kind="graph", aspect="auto",
        alt="Two graphs. (a) The exact pH of two ethanoate buffers against the concentration of the acid, from 0.1 to ten to "
            "the minus 7 moles in a litre. With equal partners it stays at 4.76 down to 0.001 and then climbs towards 7; "
            "with ten times more base it leaves 5.76 near 0.0001. (b) Sixteen measured phosphate mixtures: the pH falls "
            "from 7.00 at 0.004 mol/kg to 6.63 at 0.09, below a dashed line at 7.19.")
def ratio_fails(a, b):
    pl.plot_frame(a, 1, 7, 4, 7.4, x="[\\mathrm{HA}]", y="\\mathrm{pH}", xunit="mol/L", xticks=range(1, 8),
                  xticklabels=[f"10^{{-{k}}}" for k in range(1, 8)], yticks=(4, 5, 6, 7))
    for ratio, pk, words, at in ((1, 4.76, "1 : 1", (2.0, 4.86)), (10, 5.76, "10 : 1", (2.0, 5.86))):
        a.segment((1, pk), (6.8, pk), color="muted", width=0.8, dash="dashed")
        a.curve([(1 + k / 20, diluted(ratio, -1 - k / 20)) for k in range(119)], color="accent", width=1.6)
        a.label(at, words, pos="above", gap=0)
    a.label((6.9, 7.02), "\\mathrm{water}", pos="above left", gap=0, tick=True)
    a.caption = "thinner and thinner, computed"
    pl.plot_frame(b, 0, 0.1, 6.4, 7.4, x="[\\mathrm{H_2PO_4^-}]", y="\\mathrm{pH}", xunit="mol/kg",
                  xticks=(0, 0.02, 0.04, 0.06, 0.08, 0.1), xticklabels=("0", "0.02", "0.04", "0.06", "0.08", "0.10"),
                  yticks=(6.4, 6.6, 6.8, 7.0, 7.2, 7.4))
    b.segment((0, 7.19), (0.1, 7.19), color="muted", width=0.8, dash="dashed")
    b.points([(m, p) for m, _, p in SERIES_A], color="ink", r=2.2)
    b.label((0.06, 7.2), "\\mathrm{the\\ equation}", pos="above", gap=1, tick=True, color="muted")
    b.caption = "more and more ions, measured"
