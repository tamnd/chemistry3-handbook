"""P2, Chapter 13, fig:sea-hundred. What becomes of the next hundred molecules of carbon dioxide that stay in the water."""

from _p2_13 import BICARB, BORATE, CARB, GAS, LAST, borate, constants, shares, tint, under_air

from chb.figlib import FULL, figure
from chb.figlib import chem as ch

A, K = LAST[3] * 1e-6, constants(*LAST[:2])
(P1, C1), (P2, C2) = under_air(A, 406.5e-6, K), under_air(A, 406.5e-6 * 1.01, K)
S1, S2 = shares(P1, K), shares(P2, K)
PART = [100 * (S2[j] * C2 - S1[j] * C1) / (C2 - C1) for j in range(3)]
BOR = 100 * (borate(10 ** -P1, K) - borate(10 ** -P2, K)) / (C2 - C1)
STAY, MEET, HYDROXIDE = PART[0], -PART[2], 100 - PART[0] + PART[2] - BOR
assert [round(v) for v in (STAY, MEET, BOR, HYDROXIDE)] == [5, 64, 28, 3] and round(PART[1]) == 159
assert abs(2 * MEET + BOR + HYDROXIDE - PART[1]) < 1e-9
assert round(100 * (C2 / C1 - 1), 2) == 0.10 and round(100 * (S2[2] * C2 / (S1[2] * C1) - 1), 2) == -0.62


@figure("p2-13-hundred", size=(FULL, 2.6), kind="drawing",
        alt="A flow drawing. 100 carbon dioxide enter from the left and split into four streams, drawn to scale. 64 meet a "
            "carbonate ion and give 128 hydrogencarbonate. 28 meet a borate ion and give 28 hydrogencarbonate. 3 meet "
            "hydroxide and give 3. 5 stay carbon dioxide.")
def hundred(c):
    k = 0.036
    streams = ((64, CARB, ch.terms({"CO3^2-": 1}), 128), (28, BORATE, ch.terms({"B(OH)4-": 1}), 28),
               (3, "#6B7280", ch.terms({"OH-": 1}), 3), (5, GAS, "", 0))
    y_in, y_out = 100 * k, 5.6
    c.path([(0, 0.9), (2.2, 0.9), (2.2, 0.9 + 100 * k), (0, 0.9 + 100 * k)], closed=True, color=None, fill=tint(GAS, 0.6))
    c.label((1.1, 0.9 + 50 * k), "100\\ " + ch.tex("CO2"), pos="center")
    y_in += 0.9
    for n, colour, partner, out in streams:
        h = k * n
        top = y_out
        c.path([(2.2, y_in), (4.2, top), (8.2, top), (8.2, top - h), (4.2, top - h), (2.2, y_in - h)], closed=True, color=None,
               fill=tint(colour, 0.55))
        mid = top - h / 2
        if partner:
            c.label((6.2, mid), f"{n}\\ \\text{{meet}}\\ " + partner, pos="center", halo=n < 10)
            c.arrow((8.35, mid), (9.2, mid), width=1.0)
            c.label((9.35, mid), f"{out}\\ " + ch.tex("HCO3-"), pos="right", gap=0, color=BICARB)
        else:
            c.label((6.2, mid), f"{n}\\ \\text{{stay}}\\ " + ch.tex("CO2"), pos="center", halo=True)
        y_in -= h
        y_out = top - h - 0.55
