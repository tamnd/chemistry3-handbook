"""Q2, Chapter 6, fig:ens-three-repairs. The part of the waves in TS for four molecules, with three rules."""

from _q2_06 import FULL, GREY, SMALL, figure, num, page, table, words
from _q2_06_runs import climb, gas

H = 2.4
FOUR = (("ethane", "ethane", {}), ("butane-anti", "butane", {}), ("acetone", "acetone", {"stop": "tight"}), ("water-pair-tzvp", "pair of water molecules", {}))
ROWS = []
for s, name, more in FOUR:
    x = gas(s, **more)
    ts = {r: num.ROOM * climb(x, rule=r)["shake"] / 1000 for r in ("spring", "raised", "mixed")}
    ROWS.append((name, f"{x['waves'][0]:.0f}", *(f"{ts[r]:.1f}" for r in ("spring", "raised", "mixed")), f"{max(ts.values()) - min(ts.values()):.1f}"))


@figure("q2-06-three-repairs", size=(FULL, H), kind="drawing",
        alt="ALT")
def f(c):
    page(c, H)
    table(c, 0.2, 5.8, (4.2, 1.9, 1.7, 1.7, 1.7, 1.8), ("molecule", "lowest wave", "leave it", "lift it", "mix it", "spread"), ROWS, height=0.78)
    words(c, 6.73, 0.95, r"$TS$ of the shaking in kJ/mol at 298.15 K, limit 100 cm$^{-1}$, wave in cm$^{-1}$", size=SMALL, color=GREY)
    words(c, 6.73, 0.4, "B3LYP-D4 with def2-SVP, the pair with def2-TZVP", size=SMALL, color=GREY)
