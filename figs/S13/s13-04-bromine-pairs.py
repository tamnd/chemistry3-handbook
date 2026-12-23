"""S13, Chapter 4, fig:iso-bromine-pairs. The answer of a problem: the peaks of the pairs of bromine atoms."""

from _s13 import page
from _s13_04 import HEAVY, ISO, LIGHT
from _s13_lines import Scale

from chb.figlib import FULL, figure

P = ISO["Br"][0][2] / 100
PEAKS = ((158, P * P), (160, 2 * P * (1 - P)), (162, (1 - P) ** 2))
assert [f"{100 * s:.1f}" for _, s in PEAKS] == ["25.7", "50.0", "24.4"]


@figure("s13-04-bromine-pairs", size=(FULL, 2.0), kind="graph",
        alt="A mass spectrum with three bars: 25.7 percent at 158 u, 50.0 percent at 160 and 24.4 percent at 162.")
def pairs(c):
    page(c, FULL, 2.0)
    m = Scale(c, (2.6, 1.2, 11.6, 4.2), 156, 164)
    for (v, share), ink in zip(PEAKS, (LIGHT, "#6B7280", HEAVY), strict=True):
        m.bar(v, 100 * share, w=0.6, full=60, label=f"{100 * share:.1f}", fill=ink)
    m.axis(range(156, 165, 2), "mass of a pair", "u")
    c.text((2.6, 4.7), "share of the pairs, percent", pos="right", gap=0)
