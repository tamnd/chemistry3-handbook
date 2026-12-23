"""S15, Chapter 4, fig:kar-data-lab-cannizzaro. Six rows of the table of 1858 with one gap in each."""

from _s15 import page, table
from _s15_04 import SHARE, num

from chb.figlib import FULL, figure

COLUMNS = ("molecule", "H", "C", "N", "O", "Cl")
GAPS = (("hydrogen chloride", "Cl"), ("water", "O"), ("ammonia", "H"), ("carbon dioxide", "C"), ("ethylene", "molecule"), ("acetic acid", "O"))
for _g, _e in GAPS:                                # the gap follows from the other numbers of the row
    _parts = sum(v for k, v in SHARE[_g].items() if k not in ("molecule", _e))
    assert SHARE[_g][_e] == (_parts if _e == "molecule" else SHARE[_g]["molecule"] - _parts)


def gap(c, x, y):
    c.rounded_rect(x - 0.4, y - 0.22, x + 0.4, y + 0.22, 0.05, color="muted", width=0.8, dash="dashed")


@figure("s15-04-data-lab-cannizzaro", size=(FULL, 2.0), kind="drawing",
        alt="A table with six rows and a dashed empty place in each. Hydrogen chloride: molecule 36.5, H 1, Cl empty. Water: 18, H 2, O empty. Ammonia: 17, H empty, N 14. Carbon dioxide: 44, C empty, O 32. Ethylene: molecule empty, H 4, C 24. Acetic acid: 60, H 4, C 24, O empty.")
def gaps(c):
    page(c, FULL, 2.0)
    rows = [[g, *(gap if e == hole else num(SHARE[g][e]) if e in SHARE[g] else None for e in COLUMNS)] for g, hole in GAPS]
    table(c, 0.3, 4.95, [3.7, 2.2, 1.35, 1.35, 1.35, 1.35, 1.35], rows, heads=["gas or vapour", *COLUMNS], high=0.68, head=0.6)
