from _p8 import EDGE, STRUT, WATER, dot, page, tint

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

NA = 6.02214076e23
# name, energy that holds a mole (kJ/mol), room of a molecule at the edge (nm2), measured tension (mN/m)
LIQUIDS = [("nitrogen, 77 K", 4.94, 0.149, 8.9), ("hexane", 29.1, 0.363, 17.9), ("benzene", 31.4, 0.280, 28.2),
           ("methanol", 35.0, 0.166, 22.1), ("water", 41.5, 0.0966, 72.0)]


@figure("p8-01-estimate-against-measured", size=(FULL, 2.5), kind="graph",
        alt="Five rows on an axis from 0 to 180 millinewtons per metre. A bar shows the estimate and a dot the measured tension. For "
            "nitrogen, hexane and benzene the dot is at the low end of the bar. For methanol and water it is far below the bar.")
def estimate(c):
    page(c, FULL, 2.5)
    f = ph.Frame(c, (0, 180), (0, 5), box=(2.9, 1.2, 12.7, 5.6))
    f.axes("", "", xticks=range(0, 181, 30), yticks=[], over=(0.15, 0.0))
    for n, (name, energy, room, seen) in enumerate(LIQUIDS):
        y = 4.5 - n
        lo = energy * 1e3 / 6 / NA / (room * 1e-18) * 1e3
        p, q = f(lo, y - 0.22), f(1.5 * lo, y + 0.22)
        c.path([p, (q[0], p[1]), q, (p[0], q[1])], closed=True, color=EDGE, width=0.7, fill=tint(WATER, 0.6))
        dot(c, f(seen, y), r=0.1)
        c.text(f(0, y), STRUT + name, pos="left", gap=3)
    c.text(f(90, 0) - (0, 0.85), "mN/m")
    c.text(f(125, 4.5), STRUT + "bar: estimate, dot: measured", color="mutedtext")
