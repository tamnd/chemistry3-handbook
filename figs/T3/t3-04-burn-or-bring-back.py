"""T3, Chapter 4, fig:svt-burn-or-back. One used kilogram, two ways and two invented solvents."""

from _t3 import ENERGY, ROUND, page, says, words
from _t3_04 import USED, Paper, bar, beside, two_ways

from chb.figlib import figure


@figure("t3-04-burn-or-bring-back", size=(5.3, 3.0), kind="graph", aspect="auto",
     alt="Two pairs of bars in megajoules for one kilogram. Solvent A: burn it and buy new 40, bring it back 8, of which 5 for the still and 3 for the new part. Solvent B: burn it and buy new 5, bring it back 13.5, of which 12 for the still and 1.5 for the new part.")
def burn(c):
    page(c, 5.3, 3.0)
    p = Paper(c, (4.6, 12.6), (1.4, 6.5), (0, 40), (4.6, 0))
    p.bottom(range(0, 41, 10), "energy for one kilogram in the next turn, in MJ", grid=True)
    for k, n in enumerate("AB"):
        u, (fire, back) = USED[n], two_ways(n)
        for i, (name, parts) in enumerate((("burn it, buy new", [(fire, ENERGY, False)]), ("bring it back", [(u["still"], ROUND, False), ((1 - u["back"]) * u["make"], ENERGY, False)]))):
            y, x = p.at(0, 2.4 * k + 0.5 + 0.95 * i)[1], 4.6
            for v, ink, h in parts:
                w = v * 0.2
                bar(c, x, y - 0.33, w, 0.66, ink, hatch=h)
                x += w
            beside(c, (4.6, y), name, "left", 0.2)
            beside(c, (x, y), f"{fire if i == 0 else back:g}" if n == "B" else f"{round(fire if i == 0 else back)}", "right", 0.15)
        words(c, 0.9, p.at(0, 2.4 * k + 0.97)[1], n, size="large")
    bar(c, 8.6, 6.95, 0.4, 0.3, ROUND)
    beside(c, (9.0, 7.1), "still", "right", 0.12)
    bar(c, 4.6, 6.95, 0.4, 0.3, ENERGY)
    beside(c, (5.0, 7.1), "for new solvent", "right", 0.12)
    says(c, 13.2, 7.1, "invented numbers")
