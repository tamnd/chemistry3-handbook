"""Q2, Chapter 2, fig:lev-walk. Two roads on the map of water, and the error at each step. Data: data/Q2/many-levels, water-map.csv."""
from itertools import pairwise

from _q2_02 import BACK, FULL, HF, INK, STRUT, WAVE, card, figure, num, page, tint, water_map

ROWS, COLUMNS = ("HF", "MP2", "CCSD(T)"), ("STO-3G", "cc-pVDZ", "aug-cc-pVTZ", "aug-cc-pVQZ")
ROADS = ((HF, ((0, 0), (0, 1), (0, 2), (0, 3), (1, 3), (2, 3)), -0.12), (WAVE, ((0, 0), (1, 0), (2, 0), (2, 1), (2, 2), (2, 3)), 0.12))      # row, column


@figure("q2-02-walk-to-the-corner", size=(FULL, 2.55), kind="drawing",
        alt="A map with three rows for HF, MP2 and CCSD(T) and four columns for sets from STO-3G to aug-cc-pVQZ. In each field stands the error of the energy of making water. A grey road goes along the lowest row to the right and then up. "
            "A red road goes up first and then along the highest row to the right.")
def walk(c):
    page(c, FULL, 2.55)
    data = water_map()
    x0, y0, w, h = 2.1, 1.1, 2.75, 1.6

    def at(row, column):
        return x0 + w * (column + 0.5), y0 + h * (row + 0.5)

    for i, m in enumerate(ROWS):
        c.text((x0 - 0.2, at(i, 0)[1]), STRUT + m, pos="left", gap=0)
        for j, s in enumerate(COLUMNS):
            x, y = at(i, j)
            card(c, x - w / 2 + 0.06, y - h / 2 + 0.06, x + w / 2 - 0.06, y + h / 2 - 0.06, color="light", fill=tint(INK, 0.96))
            v = data[m, s][0]
            c.text((x - 0.8, y + 0.42), STRUT + (num(v, 0, sign=True) if round(v) else "0"))
    for j, s in enumerate(COLUMNS):
        c.text((at(0, j)[0], 0.75), STRUT + s)
    c.text((x0 + 2 * w, 0.25), STRUT + "error in kJ/mol in each field", color="muted")
    for colour, road, shift in ROADS:
        p = [(at(*q)[0] + shift, at(*q)[1] - 0.28 + shift) for q in road]
        for a, b in pairwise(p):
            c.segment(a, b, color=colour, width=2.2, layer=BACK + 1)
        for q in p:
            c.point(q, color=colour, r=2.4)
