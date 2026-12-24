"""T1, Chapter 2, Section 3. One tap in three views."""

from _t1 import GREY, WATER, page, words
from _t1_02 import card, stream, tap

from chb.figlib import FULL, figure
from chb.figlib import particles as pt

H = 2.6
V, RHO, M, NA = 0.125, 998.2, 18.015, 6.02214076e23        # L/s, g/L, g/mol
MASS_FLOW = V * RHO
MOLAR = MASS_FLOW / M
assert (f"{MASS_FLOW:.1f}", f"{MOLAR:.2f}", f"{MOLAR * NA:.1e}") == ("124.8", "6.93", "4.2e+24")


@figure("t1-02-three-views-flow", size=(FULL, H), kind="three-views",
        alt="Three panels. What you see: a running tap. What the particles do: molecules of water in a pipe that all move down past a line. What the symbols say: in each second 0.125 litres, 124.8 grams, 6.93 moles, and about 4 times 10 to the 24 molecules.")
def way(c):
    page(c, FULL, H)
    for x0, x1, t in ((0.15, 4.35, "What you see"), (4.6, 8.7, "What the particles do"), (8.95, 13.3, "What the symbols say")):
        card(c, x0, 0.15, x1, 5.75)
        words(c, (x0 + x1) / 2, 6.2, t)
    tap(c, 1.8, 3.6, 1.05, wall=1.75)
    stream(c, 1.8, 0.45, 3.6, 0.16)
    c.segment((5.35, 0.95), (5.35, 5.5), width=1.4)
    c.segment((7.55, 0.95), (7.55, 5.5), width=1.4)
    v = pt.Vessel((5.45, 1.1, 7.45, 5.4))
    pt.fill(c, v, {"H2O": 16}, r=0.2, seed=3, gap=0.02)
    c.segment((5.1, 2.9), (7.8, 2.9), color=GREY, width=1.1, dash="dashed")
    c.arrow((8.15, 3.9), (8.15, 2.1), color=WATER, width=1.6)
    pt.not_to_scale(c, (6.45, 0.55))
    words(c, 11.1, 5.2, "In each second")
    for k, t in enumerate(("0.125 L", "124.8 g", "6.93 mol")):
        words(c, 11.1, 4.35 - 0.8 * k, t, size="large")
    words(c, 11.1, 1.75, "about")
    c.label((11.1, 1.2), r"4\times10^{24}", pos="center")
    words(c, 11.1, 0.65, "molecules")
