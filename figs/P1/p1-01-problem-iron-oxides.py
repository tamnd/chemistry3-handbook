"""P1, Chapter 1, fig:ato-problem-iron-oxides. The oxygen that goes with 100 g of iron in three oxides."""

from _p1_01 import ATOM, FACE

from chb.figlib import FULL, figure

COLOURS = "real"   # dark mode of the site keeps them

OXIDES = (("X, black", 1, 1, "28.65"), ("Y, black", 3, 4, "38.20"), ("Z, red brown", 2, 3, "42.97"))
for _, iron, oxygen, tex in OXIDES:
    assert f"{100 * oxygen * ATOM['O'] / (iron * ATOM['Fe']):.2f}" == tex


@figure("p1-01-problem-iron-oxides", size=(FULL, 1.6), kind="graph",
        alt="Three bars for the oxygen that goes with 100 g of iron. The black oxide X has 28.65 g, the black oxide Y has "
            "38.20 g and the red brown oxide Z has 42.97 g.")
def iron_oxides(c):
    u = 0.21
    for k, (name, _, _, tex) in enumerate(OXIDES):
        y, w = 2.4 - 1.05 * k, float(tex) * u
        c.text((-0.25, y + 0.38), name, pos="left")
        c.path([(0, y), (w, y), (w, y + 0.76), (0, y + 0.76)], closed=True, fill=FACE["O"], width=0.7)
        c.text((w + 0.2, y + 0.38), f"{tex} g", pos="right")
    c.segment((0, 0.1), (0, 3.35), width=0.9)
