"""S13, Chapter 7, fig:roo-outer-shell-tells. The count of outer electrons beside metal and non-metal, for the main groups of the
first four rows and of rows 5 and 6."""

from _s13 import page, tile

from chb.figlib import FULL, figure

ROWS = (("H", "He"), ("Li", "Be", "B", "C", "N", "O", "F", "Ne"), ("Na", "Mg", "Al", "Si", "P", "S", "Cl", "Ar"),
        ("K", "Ca", "Ga", "Ge", "As", "Se", "Br", "Kr"))
BETWEEN = {"B", "Si", "Ge", "As"}
METALS = {"Li", "Be", "Na", "Mg", "Al", "K", "Ca", "Ga"}
ODD = {"H", "He", "B", "As"}      # 1, 2 or 3 outer electrons and no metal, or 5, 6 or 7 and no non-metal


@figure("s13-07-outer-shell-tells", size=(FULL, 2.6), kind="periodic-table",
        alt="Eight columns with 1 to 8 outer electrons. The columns 1, 2 and 3 hold metals, but for hydrogen, helium and boron, which have a thick "
            "frame. Column 4 has carbon, a non-metal, and silicon and germanium between. The columns 5, 6 and 7 hold non-metals, but for arsenic, which is between and has a thick frame too. "
            "Column 8 has the noble gases.")
def outer(c):
    page(c, FULL, 2.6)
    w, h, x0, y0 = 1.22, 1.02, 0.45, 0.95
    for i, row in enumerate(ROWS):
        for s in row:
            k = 0 if s == "H" else 1 if s == "He" else row.index(s)
            x, y = x0 + 1.32 * k, y0 + 1.12 * (3 - i)
            tile(c, x, y, s, "between" if s in BETWEEN else "metal" if s in METALS else "nonmetal", w=w, h=h)
            if s in ODD:
                c.rounded_rect(x - 0.03, y - 0.03, x + w + 0.03, y + h + 0.03, 0.06, color="ink", width=2.0)
    for k in range(8):
        c.label((x0 + 1.32 * k + w / 2, y0 + 1.12 * (3 if k < 2 else 2) + h + 0.28), str(k + 1), pos="center", size="large")
    c.text((x0 + 1.32 * 2.1, y0 + 1.12 * 3 + h + 0.28), "outer electrons", pos="right")
    for x, kind, words in ((0.5, "metal", "metal"), (3.0, "between", "between"), (5.7, "nonmetal", "non-metal")):
        tile(c, x, 0.2, r"\ ", kind, w=0.45, h=0.45)
        c.text((x + 0.55, 0.42), words, pos="right")
    c.rounded_rect(8.7, 0.2, 9.15, 0.65, 0.06, color="ink", width=2.0)
    c.text((9.25, 0.42), "not as the rule says", pos="right")
