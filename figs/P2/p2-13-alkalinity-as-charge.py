"""P2, Chapter 13, fig:sea-alkalinity-as-charge. The same water counted twice: by its carbon and by the protons that it can take."""

from _p2_13 import BICARB, BORATE, CARB, GAS, LAST, bar, borate, constants, find_ph, shares

from chb.figlib import FULL, figure
from chb.figlib import chem as ch

A, C, K = LAST[3], LAST[2], constants(*LAST[:2])
P = find_ph(A * 1e-6, C * 1e-6, K)
CO2, HCO3, CO3 = (v * C for v in shares(P, K))
BOR, OH, H = borate(10 ** -P, K) * 1e6, K[4] / 10 ** -P * 1e6, 10 ** -P * 1e6
assert abs(CO2 + HCO3 + CO3 - C) < 1e-6 and abs(HCO3 + 2 * CO3 + BOR + OH - H - A) < 1e-6
assert [round(v) for v in (C, A, CO2, HCO3, 2 * CO3, BOR, OH)] == [2002, 2305, 11, 1776, 431, 91, 7]


@figure("p2-13-alkalinity-as-charge", size=(FULL, 2.3), kind="graph",
        alt="Two level bars on one scale. Total carbon, 2002: carbon dioxide 11, hydrogencarbonate 1776, carbonate 215. "
            "Alkalinity, 2305: hydrogencarbonate 1776, carbonate counted twice 431, borate 91, hydroxide 7. The part of "
            "hydrogencarbonate has the same width in both.")
def alkalinity_as_charge(c):
    k, left = 10.0 / 2305, 1.4
    for y, parts in ((2.7, ((CO2, GAS, ""), (HCO3, BICARB, ch.tex("HCO3-") + "\\ 1776"), (CO3, CARB, "215"))),
                     (0.6, ((HCO3, BICARB, ch.tex("HCO3-") + "\\ 1776"), (CO3, CARB, "215"), (CO3, CARB, "215"),
                            (BOR, BORATE, ""), (OH, "ink", "")))):
        x = left - (k * CO2 if y > 2 else 0)
        for n, colour, words in parts:
            bar(c, x, y, x + k * n, y + 0.8, colour, 0.5, words)
            x += k * n
        if y > 2:
            c.label((left - k * CO2 - 0.12, y + 0.4), ch.tex("CO2") + "\\ 11", pos="left", gap=0, color=GAS)
            c.label((x + 0.15, y + 0.4), ch.tex("CO3^2-") + "\\ \\text{once}", pos="right", gap=0, color=CARB)
        else:
            c.label((x - k * (OH + BOR + CO3), y - 0.3), "\\text{carbonate twice}", pos="center", color=CARB)
            c.label((x + 0.15, y + 0.6), ch.tex("B(OH)4-") + "\\ 91", pos="right", gap=0, color=BORATE)
            c.label((x + 0.15, y + 0.15), ch.tex("OH-") + "\\ 7", pos="right", gap=0)
    c.text((left, 3.8), "each atom of carbon: total carbon 2002", pos="right", gap=0)
    c.text((left, 1.7), "each proton that it can take: alkalinity 2305", pos="right", gap=0)
    for x in (left, left + k * HCO3):
        c.segment((x, 2.68), (x, 1.42), color="muted", width=0.5, dash="dashed")
