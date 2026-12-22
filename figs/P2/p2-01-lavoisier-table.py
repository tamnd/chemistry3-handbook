"""P2, Chapter 1, fig:eqp-lavoisier-table. Lavoisier's fermentation: his products beside those of the balanced equation."""

from _p2_01 import CO2, SALT, molar

from chb.figlib import FULL, figure, tint
from chb.figlib import chem as ch


def pounds(lb, oz=0, gros=0, grains=0):
    """The old French pound: 16 ounces of 8 gros of 72 grains."""
    return lb + (oz + (gros + grains / 72) / 8) / 16


# the tables I, III, IV and V of the Elements of Chemistry, in the edition of 1790
SUGAR = 100 - pounds(4, 1, 4, 3)
HIS = {"CO2": pounds(35, 5, 4, 19), "C2H6O": pounds(57, 11, 1, 58)}
IN = {"O": pounds(411, 12, 6, 1.36), "H": pounds(69, 6, 0, 8.7), "C": pounds(28, 12, 4, 59), "N": pounds(0, 0, 5, 2.94)}
OUT = {"O": pounds(409, 10, 0, 54), "H": pounds(71, 8, 6, 66), "C": pounds(28, 12, 5, 59), "N": pounds(0, 0, 2, 37)}
assert abs(sum(IN.values()) - 510) < 0.001 and abs(sum(OUT.values()) - 510) < 0.001
assert {e: round(OUT[e] - IN[e], 2) for e in IN} == {"O": -2.17, "H": 2.18, "C": 0.01, "N": -0.02}
LEFT, RIGHT = {"C12H22O11": 1, "H2O": 1}, {"C2H6O": 4, "CO2": 4}
ch.conserved(LEFT, RIGHT)
NOW = {s: 4 * SUGAR / molar("C12H22O11") * molar(s) for s in HIS}
assert round(SUGAR, 1) == 95.9
assert [round(HIS[s], 1) for s in HIS] == [35.3, 57.7] and [round(NOW[s], 1) for s in HIS] == [49.3, 51.6]
ALT = ("Bars in pounds, for 95.9 pounds of sugar that ferment. Carbon dioxide: 35.3 by Lavoisier's table and 49.3 by the "
       "equation of today. Alcohol: 57.7 by his table and 51.6 by the equation.")


@figure("p2-01-lavoisier-table", size=(FULL, 1.9), alt=ALT, kind="graph")
def lavoisier_table(c):
    k, h, x0 = 0.155, 0.6, 3.6
    for i, (s, name, colour) in enumerate((("CO2", "carbon dioxide", CO2), ("C2H6O", "alcohol", SALT))):
        y = -2.0 * i
        c.text((x0 - 2.0, y - 0.7), name, pos="left", gap=0, color=colour)
        for j, (who, m) in enumerate((("his table", HIS[s]), ("today", NOW[s]))):
            b = y - 0.72 * j
            c.path([(x0, b), (x0 + k * m, b), (x0 + k * m, b - h), (x0, b - h)], closed=True, color=colour, width=0.9,
                   fill=tint(colour, 0.55 if j else 0.85))
            c.text((x0 - 0.15, b - h / 2), who, pos="left", gap=0)
            c.text((x0 + k * m + 0.15, b - h / 2), f"{m:.1f} pounds", pos="right", gap=0)
