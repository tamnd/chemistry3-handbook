"""I2, Chapter 10, fig:stb-check-order, for @chk:stb-order-metals. log K1 with NTA of zinc, manganese, copper and nickel (minteq.v4.dat), under
the letters A to D. The figure does not name the metals."""
from _i2 import page
from _i2_10 import ROWS, SIX, Frame

from chb.figlib import FULL, figure, tint

H = 2.1
HUE = "#0F6868"


@figure("i2-10-check-order-the-metals", size=(FULL, H), aspect="auto", kind="graph",
        alt="Four bars. A is 11.95 long, B 8.57, C 14.4 and D 12.79.")
def order(c):
    page(c, FULL, H)
    v = dict(zip(SIX, ROWS["NTA"]))
    f = Frame(c, 1.2, 0.95, 12.2, 5.0, (0, 16), (0.4, 4.6))
    f.axes([0, 4, 8, 12, 16], (), grid="both")
    c.label((12.2, 0.2), r"\log K_1", pos="left", gap=0)
    for k, (name, m) in enumerate(zip("ABCD", ("Zn", "Mn", "Cu", "Ni"))):
        y = f.y(4 - k)
        c.polygon([(1.2, y - 0.3), (f.x(v[m]), y - 0.3), (f.x(v[m]), y + 0.3), (1.2, y + 0.3)], fill=tint(HUE, 0.75), color=HUE, width=1.0)
        c.label((0.75, y), rf"\mathbf{{{name}}}", pos="center", gap=0)
        c.label((f.x(v[m]) + 0.15, y), ("11.95", "8.57", "14.4", "12.79")[k], pos="right", gap=0)
