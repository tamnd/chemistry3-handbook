"""P1, Chapter 8, fig:pul-bill-for-one-electron. What Na and Cs cost, and what Cl brings, for one mole of electrons."""

from _p1_08 import FIRST, KJ, LEFT, PULL, PUSH
from _p1_08_take import TAKES

from chb.figlib import FULL, figure, tint

GAIN = TAKES["Cl"] * KJ
COST = {"Na": FIRST["Na"] * KJ, "Cs": 3.893906 * KJ}      # caesium: NIST ASD
assert f"{GAIN:.1f}" == "348.6" and f"{COST['Na']:.1f}" == "495.8" and round(COST["Cs"] - GAIN) == 27
assert f"{COST['Na'] - GAIN:.1f}" == "147.3"


@figure("p1-08-bill-for-one-electron", size=(FULL, 2.5), kind="graph",
        alt="Two pairs of bars in kilojoules per mole. Sodium costs 496 and chlorine brings 349, so 147 are missing. Caesium, the "
            "cheapest giver, costs 376 and chlorine brings 349, so 27 are missing.")
def one_electron(c):
    k = 9.2 / 520
    h = 0.55
    for top, s in ((0, "Na"), (-2.3, "Cs")):
        for y, e, colour, words in ((top, COST[s], PULL, rf"\mathrm{{{s}}}\ \text{{costs}}"), (top - h - 0.12, GAIN, LEFT, r"\mathrm{Cl}\ \text{brings}")):
            c.polygon([(0, y), (k * e, y), (k * e, y - h), (0, y - h)], fill=tint(colour, 0.5), color=colour, width=0.8)
            c.label((-0.1, y - h / 2), words, pos="left", gap=3)
            c.text((k * e / 2, y - h / 2), f"{e:.0f}", pos="center", gap=0)
        y = top - h - 0.12
        c.polygon([(k * GAIN, y), (k * COST[s], y), (k * COST[s], y - h), (k * GAIN, y - h)], color=PUSH, width=1.2, dash="dashed")
        c.text((k * COST[s], y - h / 2), f"{COST[s] - GAIN:.0f} missing", pos="right", color=PUSH, gap=5)
    c.text((k * COST["Cs"] + 0.4, -2.3 - h / 2), "in kJ/mol", pos="right", color="muted", gap=5)
