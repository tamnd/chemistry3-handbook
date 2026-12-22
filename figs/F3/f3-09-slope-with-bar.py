"""F3, Chapter 9, fig:fit-slope-with-bar. Three slopes against the value that one would like, each in its own uncertainties."""

from _f3_09 import LINE, READ, fit, near

from chb.figlib import WIDE, figure
from chb.figlib import physics as ph

# ln of the iodide and ln of the rate: the table of ex:fas-order-iodine in P2, Chapter 6.
IODIDE = fit([1.252, 1.648, 1.927, 2.316, 2.587], [-0.329, 0.214, 1.004, 1.865, 2.706])
assert near(IODIDE.b, 2.30, 2) and near(IODIDE.ub, 0.17, 2)
# Certified by NIST for the 36 pairs of ozone readings of Norris.
OZONE_B, OZONE_U = 1.00211681802045, 0.000429796848199937
FAR = [(OZONE_B - 1) / OZONE_U, (2.30 - 2) / 0.17, (2.30 - 1) / 0.17]
assert near(FAR[0], 4.9, 1) and near(FAR[1], 1.8, 1) and near(FAR[2], 7.6, 1)
ROWS = [("ozone: is it 1?", "$1.00212 \\pm 0.00043$", FAR[0]), ("iodide: is it 2?", "$2.30 \\pm 0.17$", FAR[1]),
        ("iodide: is it 1?", "$2.30 \\pm 0.17$", FAR[2])]


@figure("f3-09-slope-with-bar", size=(WIDE, 1.9), kind="graph",
        alt="An axis that counts uncertainties from the value asked for, with a shaded zone up to 2. The ozone slope lies "
            "4.9 uncertainties from 1. The order in iodide lies 1.8 from 2, inside the zone, and 7.6 from 1.")
def slope_with_bar(c):
    f = ph.Frame(c, (-1, 10), (0, 3), box=(0, 0, 7.6, 3.0))
    c.polygon([f(-1, 0), f(2, 0), f(2, 3), f(-1, 3)], fill="light", color="light", width=0.2)
    f.axes("", "", xticks=range(0, 10), yticks=(), grid=False, yat=0)
    c.text(f(4.5, 0), "distance from the asked value, in uncertainties", pos="below", gap=16)
    for k, (name, value, far) in enumerate(ROWS):
        y = 2.5 - k
        f.errorbars([far], [y], xerr=1, color=LINE if far > 2 else READ, r=2.6, cap=6)
        c.text(f(-1, y) + (0, 0.17), name, pos="left", gap=6)
        c.text(f(-1, y) - (0, 0.19), value, pos="left", gap=6, color="muted", size="footnotesize")
        c.text(f(far + 1, y), f"{far:.1f}", pos="right", gap=4)
