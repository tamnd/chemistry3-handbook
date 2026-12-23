"""S15, Chapter 6, fig:lou-grams-do-not-follow. Bars for the moles and bars for the grams of the same reaction."""

from _s15 import GREY, MARK, page
from _s15_06 import M, bars, fm

from chb.figlib import FULL, figure, tint

G = [2 * M["H2"], M["O2"], 2 * M["H2O"]]
assert [f"{g:.1f}" for g in G] == ["4.0", "32.0", "36.0"] and abs(G[0] + G[1] - G[2]) < 0.001
NAMES = [fm("H2"), fm("O2"), fm("H2O")]


@figure("s15-06-grams-do-not-follow", size=(FULL, 2.1), kind="graph",
        alt="Left three bars for the moles: H2 2 mol, O2 1 mol, H2O 2 mol. Right three bars for the grams: H2 4.0 g, O2 32.0 g, H2O 36.0 g. A dashed line cuts the last bar into 32.0 g and 4.0 g.")
def f(c):
    page(c, FULL, 2.1)
    for x, name in ((3.1, "moles"), (10.1, "grams")):
        c.text((x, 5.0), name, color=MARK)
        c.segment((x - 2.6, 0.8), (x + 2.6, 0.8), width=0.9)
    fill = [tint(GREY, 0.75), tint("#B91C1C", 0.65), tint("#0369A1", 0.65)]
    bars(c, 1.5, 0.8, [2, 1, 2], 0.95, w=0.9, step=1.6, fills=fill, words=["2 mol", "1 mol", "2 mol"], names=NAMES)
    k = 3.55 / 36.04
    at = bars(c, 8.5, 0.8, G, k, w=0.9, step=1.6, fills=fill, words=["4.0 g", "32.0 g", "36.0 g"], names=NAMES)
    c.segment((at[1] + 0.45, 0.8 + k * G[1]), (at[2] + 0.45, 0.8 + k * G[1]), width=0.8, dash="dashed")
    c.text((at[2] + 0.55, 0.8 + k * (G[1] + 2.0)), "4.0 g", pos="right")
