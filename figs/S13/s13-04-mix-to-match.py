"""S13, Chapter 4, fig:iso-mix-to-match. Three isotopes of magnesium: different shares, the same mean. The figure that moves is
interactive/mix-to-match."""

from _s13 import page
from _s13_04 import ISO, WALL, bars

from chb.figlib import FULL, figure

M = [m for _, m, _ in ISO["Mg"]]
MIXES = ((84.0, 0.0, 16.0), (79.0, 10.0, 11.0), (69.0, 30.0, 1.0))
for _m in MIXES:
    assert sum(_m) == 100 and f"{sum(a * s for a, s in zip(M, _m, strict=True)) / 100:.3f}" == WALL["Mg"] == "24.305"
assert [round(s) for *_, s in ISO["Mg"]] == [79, 10, 11]


@figure("s13-04-mix-to-match", size=(FULL, 2.3), kind="graph",
        alt="Three mass spectra with bars at 24, 25 and 26 u. The first has 84, 0 and 16 percent, the second 79, 10 and 11, and the third 69, 30 and 1. "
            "All three have the mean 24.305 u. The one in the middle is the magnesium of nature.")
def mixes(c):
    page(c, FULL, 2.3)
    for k, (mix, words) in enumerate(zip(MIXES, ("(a)", "(b) in nature", "(c)"), strict=True)):
        x = 0.9 + 4.35 * k
        bars(c, "Mg", (x, 1.55, x + 3.5, 4.6), 23.3, 26.7, (24, 25, 26), shares=mix, fixed=0, w=0.5, name=False)
        c.text((x + 1.75, 5.2), words, pos="center")
        c.text((x + 1.75, 0.6), "mean 24.305 u", pos="center", color="#7E22CE")
