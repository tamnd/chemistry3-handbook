"""P2, Chapter 11, fig:ele-metal-displaces. Four metals in the solutions of four ions: who gets a coat?"""

from _p2_11 import BLUE, COPPER, ZINC, liquid, plate
from _p2_11_table import E0

from chb.figlib import MARK, WIDE, figure
from chb.figlib import chem as ch
from chb.figlib import elements as el

COLOURS = "real"   # dark mode of the site keeps them

METALS = ("Zn", "Fe", "Cu", "Ag")
IONS = {"Zn": "Zn^2+", "Fe": "Fe^2+", "Cu": "Cu^2+", "Ag": "Ag+"}
STRIP = {"Zn": ZINC, "Fe": "#5B6470", "Cu": COPPER, "Ag": el.colour("Ag")}
WATER = {"Zn": ("muted", 0.93), "Fe": ("#7F9A62", 0.75), "Cu": (BLUE, 0.6), "Ag": ("muted", 0.93)}
COAT = {(m, i): E0[i] > E0[m] for m in METALS for i in METALS}
assert sum(COAT.values()) == 6 and COAT["Zn", "Cu"] and COAT["Cu", "Ag"] and not COAT["Cu", "Zn"]


@figure("p2-11-metal-displaces", size=(WIDE, 3.5), kind="drawing",
        alt="A grid of sixteen small glasses. The rows are strips of zinc, iron, copper and silver, and the columns are "
            "solutions of the ions of the same four metals. A strip gets a coat of the other metal in six glasses: "
            "zinc in the ions of iron, copper and silver, iron in the ions of copper and silver, and copper in silver "
            "ions. The other ten stay clean.")
def grid(c):
    dx, dy = 2.5, 1.62
    for j, i in enumerate(METALS):
        c.label((j * dx + 0.75, 1.6), ch.tex(IONS[i]), pos="center")
    for r, m in enumerate(METALS):
        y = -r * dy
        c.text((-0.55, y + 0.55), {"Zn": "zinc", "Fe": "iron", "Cu": "copper", "Ag": "silver"}[m], pos="left", gap=0)
        for j, i in enumerate(METALS):
            x = j * dx
            colour, k = WATER[i]
            liquid(c, x, y, x + 1.5, y + 0.85, colour, k)
            c.path([(x, y + 1.05), (x, y), (x + 1.5, y), (x + 1.5, y + 1.05)], width=0.8)
            plate(c, x + 0.62, y + 0.12, x + 0.88, y + 1.25, STRIP[m])
            if COAT[m, i]:
                for s, t in ((0.55, 0.2), (0.58, 0.42), (0.55, 0.64), (0.95, 0.24), (0.92, 0.46), (0.95, 0.66),
                             (0.75, 0.12)):
                    c.circle((x + s, y + t), 0.125, width=0.35, fill=STRIP[i], layer=MARK)
