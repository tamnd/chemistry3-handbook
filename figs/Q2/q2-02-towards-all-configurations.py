"""Q2, Chapter 2, fig:lev-towards-all. The energy that four methods find for water in 6-31G. Data: data/Q2/small-pairs, water-steps.csv; the exact answer from data/Q1/bonds-hf."""
from _q2_02 import COLOUR, FULL, INK, KJ, STRUT, bar, computed, figure, lines, num, page, table

ALL = -76.120876


@figure("q2-02-towards-all-configurations", size=(FULL, 2.45), kind="drawing",
        alt="Four bars that grow to the right, for HF, MP2, CCSD and CCSD(T). The bar of HF has no length. The others nearly reach the line of the exact answer, which is 359.4 kilojoules per mole away from HF.")
def towards(c):
    page(c, FULL, 2.45)
    e = {r["method"]: float(r["energy_Eh"]) for r in table("small-pairs", "water-steps")}
    whole = (e["HF"] - ALL) * KJ
    assert abs(whole - 359.4) < 0.1
    x0, wide = 2.0, 7.6
    c.segment((x0 + wide, 0.95), (x0 + wide, 5.55), color=INK, width=1.2, dash="dashed")
    lines(c, x0 + wide, 5.85, "all determinants")
    for i, k in enumerate(("HF", "MP2", "CCSD", "CCSD(T)")):
        y, found = 4.6 - 1.05 * i, (e["HF"] - e[k]) * KJ
        c.text((x0 - 0.2, y + 0.3), STRUT + k, pos="left", gap=0, color=COLOUR[k])
        if found > 0:
            bar(c, x0, y, x0 + wide * found / whole, y + 0.6, COLOUR[k])
        else:
            computed(c, (x0, y + 0.3), COLOUR[k])
        c.text((x0 + wide + 0.3, y + 0.3), STRUT + num(whole - found, 1) + " kJ/mol missing", pos="right", gap=0)
    c.arrow((x0, 0.95), (x0 + wide + 0.6, 0.95), color="muted", width=0.9)
    for v in (0, 100, 200, 300):
        c.segment((x0 + wide * v / whole, 0.88), (x0 + wide * v / whole, 1.02), color="muted", width=0.9)
        c.text((x0 + wide * v / whole, 0.62), STRUT + str(v), color="muted", size="small")
    c.text((x0 + wide / 2, 0.2), STRUT + "energy under HF, kJ/mol", color="muted")
