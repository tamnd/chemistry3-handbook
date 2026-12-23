"""S13, Chapter 4, fig:iso-lead-from-two-mines. The lead of a common ore, and a mixture with the mean that was found for lead from a uranium ore.

The first shares are computed from the counts of the Bunker Hill mine, 1 to 16.259 to 15.387 to 35.962 (refs/usgsbelt1984.yaml, table 2,
number 27). For the second lead only the mean was measured, 206.6 (refs/richards1919.yaml, page 5). The bars are one mixture with this
mean: the first lead with more lead-206."""

from _s13 import page
from _s13_04 import ISO, MEAN, bars

from chb.figlib import FULL, figure

COUNTS = (1, 16.259, 15.387, 35.962)
M = [m for _, m, _ in ISO["Pb"]]
ORE = [100 * n / sum(COUNTS) for n in COUNTS]
A1 = sum(m * s for m, s in zip(M, ORE, strict=True)) / 100
A2 = 206.6
MORE = (A1 - A2) / (A1 - M[1])
MIX = [(1 - MORE) * s + (100 * MORE if k == 1 else 0) for k, s in enumerate(ORE)]
assert f"{A1:.2f}" == "207.22" and [f"{s:.1f}" for s in ORE] == ["1.5", "23.7", "22.4", "52.4"]
assert [f"{s:.1f}" for s in MIX] == ["0.7", "61.7", "11.3", "26.3"] and abs(sum(m * s for m, s in zip(M, MIX, strict=True)) / 100 - A2) < 1e-9


@figure("s13-04-lead-from-two-mines", size=(FULL, 2.5), kind="graph",
        alt="Two mass spectra of lead with bars at 204, 206, 207 and 208 u. The lead of a common ore has 1.5, 23.7, 22.4 and 52.4 percent and the mean "
            "207.22 u. A lead with more lead-206 has 0.7, 61.7, 11.3 and 26.3 percent and the mean 206.6 u.")
def lead(c):
    page(c, FULL, 2.5)
    for x, shares, words, mean in ((0.9, ORE, "lead of a common ore", f"{A1:.2f}"), (7.4, MIX, "with more lead-206", f"{A2:.1f}")):
        s = bars(c, "Pb", (x, 1.35, x + 5.4, 4.9), 203, 209, (204, 206, 207, 208), full=65, shares=shares, w=0.5, name=False)
        c.segment((s(float(mean)), 3.35), (s(float(mean)), 5.15), color=MEAN, width=1.2, dash="dashed")
        c.label((s(float(mean)), 5.15), mean, pos="above", color=MEAN, gap=1.5, tick=True)
        c.text((x + 2.7, 0.35), words, pos="center")
