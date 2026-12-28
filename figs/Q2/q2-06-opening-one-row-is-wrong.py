"""Q2, Chapter 6, fig:ens-opening. Six computed entropies beside the values of the tables. The odd row is not marked."""

from _q2_06 import FULL, GREY, HYBRID, SMALL, figure, page, table, words
from _q2_06_runs import SIX, climb, gas

H = 2.35
NAMES = {"water": r"water, H$_2$O", "ammonia": r"ammonia, NH$_3$", "nitrogen": r"nitrogen, N$_2$", "carbon-monoxide": "carbon monoxide, CO",
         "carbon-dioxide": r"carbon dioxide, CO$_2$", "butane-anti": r"butane, C$_4$H$_{10}$"}
ROWS = [(NAMES[s], str(len(gas(s)["waves"])), f"{climb(gas(s))['S']:.1f}", f"{gas(s)['book']:.1f}") for s in SIX]


@figure("q2-06-opening-one-row-is-wrong", size=(FULL, H), kind="drawing",
        alt="ALT")
def f(c):
    page(c, H)
    table(c, 0.3, 5.75, (5.0, 2.2, 2.9, 2.9), ("gas", "waves", "computed", "in the table"), ROWS, height=0.64, colours={(i, 2): HYBRID for i in range(6)})
    words(c, 6.73, 0.35, r"entropy in J/(mol K) at 298.15 K and 1 bar, computed with B3LYP-D4 and def2-SVP", size=SMALL, color=GREY)
