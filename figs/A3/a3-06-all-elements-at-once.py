"""A3, Chapter 6, fig:flm-all-at-once. Eight lines of eight metals on one axis."""

from _a3 import page, tint
from _a3_06 import words
from _a3_numbers import PLASMA

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

H = 2.3
IONS = ("Mn", "Fe", "Ni", "Ca", "Mg")
ROW = {"Zn": 0, "Ni": 1, "Mn": 2, "Fe": 0, "Mg": 1, "Ca": 2, "Cu": 0, "Na": 0}
assert set(ROW) == set(PLASMA)


@figure("a3-06-all-elements-at-once", size=(FULL, H), aspect="auto", kind="spectrum",
        alt="An axis from 200 to 620 nanometres with eight lines, whose heights only make room for the names: zinc at 213.9, nickel at 231.6, manganese at 257.6, iron at 259.9, magnesium at 279.1, calcium at 315.9, copper at 324.8 and sodium at 589.0. "
            "Only sodium lies in the part that the eye can see. Lines of ions are solid, lines of atoms are dashed.")
def lines(c):
    page(c, FULL, H)
    f = ph.Frame(c, (200, 620), (0, 1), box=(0.6, 1.1, 12.9, 5.4))
    (x0, y0), (x1, y1) = f(400, 0), f(620, 0.93)
    c.polygon([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], fill=tint("#A16207", 0.88), color=None)
    f.axes("", "", "", "", xticks=range(200, 601, 50), yticks=(), grid=False, over=(0.2, 0))
    for m, (nm, _) in PLASMA.items():
        ink = "#86198F" if m in IONS else "#1D4ED8"
        top = 0.62 + 0.13 * ROW[m]
        c.path([f(nm, 0), f(nm, top)], color=ink, width=1.8, dash="solid" if m in IONS else "dashed")
        words(c, f(nm, 0)[0] + (0.18 if m == "Fe" else 0), f(0, top)[1] + 0.25, m, color=ink)
    words(c, (x0 + x1) / 2, 4.6, "the eye sees this part", color="mutedtext")
    words(c, 6.75, 0.3, "wavelength in nm", color="mutedtext")
    c.segment((7.4, 3.3), (8.1, 3.3), color="#86198F", width=1.8)
    words(c, 8.25, 3.3, "line of an ion", pos="right", color="#86198F")
    c.path([(7.4, 2.8), (8.1, 2.8)], color="#1D4ED8", width=1.8, dash="dashed")
    words(c, 8.25, 2.8, "line of an atom", pos="right", color="#1D4ED8")
