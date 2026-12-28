"""T3, Chapter 10, fig:lca-then-solvent. The third pass, with the solvent that does not come back."""

from _t3 import GONE, GREY, page, says, words
from _t3_10 import NEW, OLD, ROADS, bar

from chb.figlib import figure


@figure("t3-10-then-the-solvent", size=(5.3, 2.8), kind="graph", aspect="auto",
        alt="Two stacked bars of waste for one kilogram. Older road: 3.70 kilograms from reagents and 6.00 of lost solvent, E is 9.70. Road of 1992: 0.77 and 2.40, E is 3.17.")
def fig(c):
    page(c, 5.3, 2.8)
    k = 1.13
    for y, t, n, r in ((4.3, "older road", "older", OLD), (1.9, "road of 1992", "newer", NEW)):
        words(c, 0.5, y + 1.5, f"{t}: {ROADS[n]['solvent']:.0f} kg of solvent go in, 80\\% come back", pos="right")
        bar(c, 0.5, y, r["e"] * k, 0.8, GONE, hatch=True)
        bar(c, 0.5 + r["e"] * k, y, r["lost"] * k, 0.8, GREY)
        words(c, 0.5 + r["e"] * k / 2, y + 1.05, f"{r['e']:.2f}")
        words(c, 0.5 + (r["e"] + r["lost"] / 2) * k, y + 0.4, f"solvent {r['lost']:.2f}")
        words(c, 0.62 + (r["e"] + r["lost"]) * k, y + 0.4, f"E = {r['e'] + r['lost']:.2f}", pos="right")
    words(c, 0.5, 1.2, "hatched: from the reagents", pos="right", colour="mutedtext")
    says(c, 13.2, 0.45, "our round numbers for the solvent, no water counted")
