"""Q2, Chapter 6, fig:ens-noise. The three lowest waves of acetone with three stop rules and two grids."""

from _q2_06 import FULL, GREY, SMALL, TURN, figure, num, page, table, words
from _q2_06_runs import gas

H = 2.75
ROWS = []
for grid in ("coarse", "fine"):
    for stop in ("loose", "usual", "tight"):
        w = gas("acetone", stop=stop, grid=grid)["waves"]
        name = [f"{abs(x):.0f}" + ("i" if x < 0 else "") for x in w[:3]]
        ROWS.append((grid, stop, *name, f"{num.ROOM * sum(num.shake(x) for x in w[:3] if x > 0) / 1000:.1f}"))


@figure("q2-06-noise-of-a-loose-stop", size=(FULL, H), kind="drawing",
        alt="ALT")
def f(c):
    page(c, H)
    table(c, 0.3, 6.75, (1.8, 2.0, 1.9, 1.9, 1.9, 3.4), ("grid", "stop rule", "lowest", "second", "third", "$TS$ of the three"), ROWS, height=0.72, left=2,
          colours={(i, 2): TURN for i in range(6)})
    words(c, 6.73, 0.45, r"waves of acetone in cm$^{-1}$, $TS$ in kJ/mol at 298.15 K, B3LYP-D4 and def2-SVP", size=SMALL, color=GREY)
