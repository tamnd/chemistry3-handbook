"""S15, Chapter 3, fig:tbl-water-inside-counts-too. The molar mass of CuSO4 with five waters as a bar of six parts."""

from _s15 import GREY, MARK, WATER, page
from _s15_03 import molar

from chb.figlib import FULL, elements, figure, tint
from chb.figlib import chem as ch

SALT = molar({"Cu": 1, "S": 1, "O": 4})
WHOLE = SALT + 5 * 18.02
assert f"{SALT:.1f}" == "159.6"
assert f"{WHOLE:.1f}" == "249.7"


@figure("s15-03-water-inside-counts-too", size=(FULL, 1.65), kind="drawing",
        alt="A bar of six parts, drawn to scale. The first long part is CuSO4 with 159.6. Five short blue parts are five molecules of water with 18.02 each. The whole bar is 249.7 g/mol.")
def f(c):
    page(c, FULL, 1.65)
    x, y, k = 0.35, 1.3, 12.7 / WHOLE
    c.path([(x, y), (x + k * SALT, y), (x + k * SALT, y + 1.35), (x, y + 1.35)], closed=True, width=0.9, fill=tint(GREY, 0.88))
    for i, s in enumerate(["Cu", "S", "O", "O", "O", "O"]):
        elements.atom(c, (x + 1.1 + 1.15 * i, y + 0.68), s, r=0.42)
    for i in range(5):
        u = x + k * (SALT + i * 18.02)
        c.path([(u, y), (u + k * 18.02, y), (u + k * 18.02, y + 1.35), (u, y + 1.35)], closed=True, width=0.9, fill=tint(WATER, 0.8))
        ch.molecule(c, (u + k * 9.01, y + 0.68), "H2O", r=0.22)
    c.label((x + k * SALT / 2, y + 1.45), r"\mathrm{CuSO_4}:\ 159.6", pos="above")
    c.label((x + k * (SALT + 45.05), y + 1.45), r"5 \times 18.02 = 90.1", pos="above", color=WATER)
    c.path([(x, y - 0.15), (x, y - 0.35), (x + 12.7, y - 0.35), (x + 12.7, y - 0.15)], color=MARK, width=0.9)
    c.label((x + 6.35, y - 0.75), r"\mathrm{CuSO_4\cdot 5\,H_2O}:\ 249.7\ \mathrm{g/mol}", pos="center")
