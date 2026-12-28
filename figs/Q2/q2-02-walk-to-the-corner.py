"""Q2, Chapter 2, fig:lev-walk. Two roads on the map of water, and the error at each step. Data: data/Q2/water-map, map.csv."""
from itertools import pairwise

from _q2_02 import BACK, FULL, HF, INK, SET, STRUT, WAVE, card, figure, num, page, table, tint

ROADS = ((HF, (("HF", "sto-3g"), ("HF", "cc-pvdz"), ("HF", "cc-pvtz"), ("HF", "cc-pvqz"), ("MP2", "cc-pvqz"), ("CCSD(T)", "cc-pvqz")), -0.12),
         (WAVE, (("HF", "sto-3g"), ("MP2", "sto-3g"), ("CCSD(T)", "sto-3g"), ("CCSD(T)", "cc-pvdz"), ("CCSD(T)", "cc-pvtz"), ("CCSD(T)", "cc-pvqz")), 0.12))
ROWS, COLUMNS = ("HF", "MP2", "CCSD(T)"), ("sto-3g", "cc-pvdz", "cc-pvtz", "cc-pvqz")


@figure("q2-02-walk-to-the-corner", size=(FULL, 2.55), kind="drawing",
        alt="A map with three rows for HF, MP2 and CCSD(T) and four columns for sets from STO-3G to cc-pVQZ. In each field stands the error of the energy that takes water apart. A grey road goes along the lowest row to the right and then up. "
            "A red road goes up first and then along the highest row to the right.")
def walk(c):
    page(c, FULL, 2.55)
    data = {(r["method"], r["set"]): float(r["to_atoms_kJ_mol"]) - 974.8 for r in table("water-map", "map")}
    x0, y0, w, h = 2.1, 1.1, 2.75, 1.6

    def at(place):
        return x0 + w * (COLUMNS.index(place[1]) + 0.5), y0 + h * (ROWS.index(place[0]) + 0.5)

    for m in ROWS:
        c.text((x0 - 0.2, at((m, "sto-3g"))[1]), STRUT + m, pos="left", gap=0)
        for s in COLUMNS:
            x, y = at((m, s))
            card(c, x - w / 2 + 0.06, y - h / 2 + 0.06, x + w / 2 - 0.06, y + h / 2 - 0.06, color="light", fill=tint(INK, 0.96))
            c.text((x, y + 0.42), STRUT + num(data[m, s], 0, sign=True))
    for s in COLUMNS:
        c.text((at(("HF", s))[0], 0.75), STRUT + SET[s])
    c.text((x0 + 2 * w, 0.25), STRUT + "error in kJ/mol in each field", color="muted")
    for colour, road, shift in ROADS:
        p = [(at(q)[0] + shift, at(q)[1] - 0.28 + shift) for q in road]
        for a, b in pairwise(p):
            c.segment(a, b, color=colour, width=2.2, layer=BACK + 1)
        for q in p:
            c.point(q, color=colour, r=2.4)
