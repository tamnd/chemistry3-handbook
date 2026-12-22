"""F1, Chapter 3, fig:bal-long-check. The oxygen atoms on the two sides of the long equation."""

from _f1_03 import BLUE, GREEN, PURPLE, RED, VIOLET, excess, table

from chb.figlib import FULL, figure, tint
from chb.figlib import chem as ch

G = "Cr7N66H96C42O24"
LIST = (G, "KMnO4", "H2SO4", "K2Cr2O7", "MnSO4", "CO2", "KNO3", "K2SO4", "H2O")
NU = (-10, -1176, -1399, 35, 1176, 420, 660, 223, 1879)
assert not any(excess(table(LIST, ("Cr", "C", "N", "Mn", "K", "S", "H", "O")), NU))
O = [abs(n) * a for n, a in zip(NU, table(LIST, ("Cr", "C", "N", "Mn", "K", "S", "H", "O"))[-1], strict=True)]
assert sum(O[:3]) == sum(O[3:]) == 10540
COL = (RED, PURPLE, BLUE, RED, PURPLE, GREEN, VIOLET, BLUE, GREEN)


@figure("f1-03-long-check", size=(FULL, 2.7), kind="graph",
        alt="Two bars of the same length, 10,540 oxygen atoms each. In: 240 in G, 4,704 in permanganate and 5,596 in sulfuric acid. Out: 245 in dichromate, "
            "4,704 in manganese sulfate, 840 in carbon dioxide, 1,980 in potassium nitrate, 892 in potassium sulfate and 1,879 in water.")
def long_check(c):
    w = 17.0 / 10540
    for y, part, word in ((5.0, range(0, 3), "goes in"), (1.6, range(3, 9), "comes out")):
        x = 0.0
        c.text((-0.3, y), word, pos="left", gap=0)
        for k, j in enumerate(part):
            x1 = x + O[j] * w
            c.polygon([(x, y - 0.55), (x1, y - 0.55), (x1, y + 0.55), (x, y + 0.55)], fill=tint(COL[j], 0.65), color=COL[j], width=1.0)
            mid, small = (x + x1) / 2, x1 - x < 1.2
            name = r"\mathrm{G}" if j == 0 else ch.tex(LIST[j])
            n = f"{O[j]:,}".replace(",", "{,}")
            if small:
                c.label((max(mid, 0.35), y + 1.0), name, pos="center", size="footnotesize")
                c.label((max(mid, 0.35), y - 1.0), n, pos="center", size="footnotesize")
            else:
                c.label((mid, y + 1.0), name, pos="center", size="footnotesize")
                c.label((mid, y), n, pos="center", size="footnotesize")
            x = x1
        assert abs(x - 17) < 1e-9
    c.text((8.5, 3.35), "10,540 atoms of oxygen", pos="center")
    c.view(-2.6, 17.3, 0.3, 6.5)
