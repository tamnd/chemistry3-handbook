"""P7, Chapter 9, fig:way-oxygen-to-iron. The most that iron can lose in a year against the thickness of the still layer."""

import math

from _p7 import STRUT, page
from _p7_09 import MARK, names

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

D_O2, C_O2, IRON, DENSITY, YEAR = 2.1e-9, 0.258, 55.845e-3, 7870.0, 3.156e7    # m^2/s, mol/m^3, kg/mol, kg/m^3, s


def loss(mm):
    """In mm for a year, for a still layer of this many mm. Two iron atoms for each molecule of oxygen."""
    return 1e3 * 2 * D_O2 * C_O2 / (1e-3 * mm) * IRON / DENSITY * YEAR


assert [round(loss(d), 2) for d in (0.1, 0.2, 0.5, 1, 2)] == [2.43, 1.21, 0.49, 0.24, 0.12]


@figure("p7-09-oxygen-to-iron", size=(FULL, 3.0), kind="graph",
        alt="The loss of iron in millimetres for a year against the thickness of the still layer in millimetres, both axes with powers of ten. A straight line falls from 2.4 at 0.1 millimetres to 0.12 "
            "at 2 millimetres. A dot marks 0.5 millimetres and a loss of 0.49.")
def iron(c):
    page(c, FULL, 3.0)
    lg = math.log10
    f = ph.Frame(c, (lg(0.08), lg(2.5)), (-1, lg(5)), box=(1.6, 1.25, 9.6, 6.5))
    tx, ty = (0.1, 0.2, 0.5, 1, 2), (0.1, 0.2, 0.5, 1, 2, 5)
    f.axes("", "", "", "", xticks=[lg(v) for v in tx], xticklabels=[f"{v:g}" for v in tx], yticks=[lg(v) for v in ty], yticklabels=[f"{v:g}" for v in ty], over=0.12)
    names(c, f, "still layer, mm", "loss of iron in a year, mm", down=0.85, up=0.2)
    c.segment(f(lg(0.08), lg(loss(0.08))), f(lg(2.4), lg(loss(2.4))), color="accent", width=2.4)
    c.circle(f(lg(0.5), lg(loss(0.5))), 0.1, color="ink", width=0.5, fill="ink", layer=MARK)
    c.text(f(lg(0.5), lg(loss(0.5))), STRUT + "0.49 mm", pos=45, gap=5)
    for y, words in ((5.2, "thin layer:"), (4.75, "much is lost"), (2.5, "thick layer:"), (2.05, "little is lost")):
        c.text((10.1, y), STRUT + words, pos="right", gap=0, color="mutedtext")
