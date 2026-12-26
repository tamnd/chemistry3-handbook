"""I2, Chapter 10, fig:stb-foretell. log K1 of cobalt(II) with seven ligands: the mean of iron(II) and nickel(II), and the table (minteq.v4.dat)."""
from _i2 import STRUT, page
from _i2_10 import ROWS, Frame

from chb.figlib import FULL, figure

H = 2.8
RING, FULLDOT = "#B45309", "#1D4ED8"
SET = ("acetate", "glycine", "en", "citrate", "salicylate", "NTA", "EDTA")


@figure("i2-10-foretell-cobalt", size=(FULL, H), aspect="auto", kind="graph",
        alt="Seven rows, one for each ligand, over an axis from 0 to 20. An open ring and a full point stand in each, nearly on top of each other. "
            "The largest distance is 0.3.")
def cobalt(c):
    page(c, FULL, H)
    f = Frame(c, 2.6, 1.0, 13.0, 6.2, (0, 20), (0.4, 7.6))
    f.axes([0, 5, 10, 15, 20], (), grid="both")
    c.label((13.0, 0.25), r"\log K_1", pos="left", gap=0)
    miss = []
    for k, name in enumerate(SET):
        y, v = f.y(7 - k), ROWS[name]
        guess = (v[1] + v[3]) / 2
        miss.append(abs(guess - v[2]))
        c.segment((2.6, y), (13.0, y), color="light", width=0.5)
        c.text((2.4, y), STRUT + name, pos="left", gap=0)
        c.circle((f.x(v[2]), y), 0.085, fill=FULLDOT, color=FULLDOT, width=0.6)
        c.circle((f.x(guess), y), 0.17, fill=None, color=RING, width=1.5)
    assert max(miss) < 0.3
    c.circle((3.0, 6.72), 0.17, fill=None, color=RING, width=1.5)
    c.text((3.3, 6.72), STRUT + "mean of iron and nickel", pos="right", gap=0, color=RING)
    c.circle((9.0, 6.72), 0.085, fill=FULLDOT, color=FULLDOT, width=0.6)
    c.text((9.25, 6.72), STRUT + "table", pos="right", gap=0, color=FULLDOT)
