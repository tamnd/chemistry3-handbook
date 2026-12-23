"""E1, Chapter 3, fig:tee-wall. The pH of the balance for water with more and less calcium, with three people on the line."""

from _e1 import tint
from _e1_03 import ACID, STRUT, balance

from chb.figlib import BACK, FULL, figure
from chb.figlib import physics as ph


@figure("e1-03-no-single-wall", size=(FULL, 2.6), kind="graph",
        alt="A line that falls from pH 6.6 at 0.1 millimoles of calcium in a litre to pH 4.8 at 3 millimoles. Under it the mineral goes, over it the mineral comes. Three points "
            "lie on it: 0.5 and 5.7, 1 and 5.3, 2 and 5.0.")
def wall(c):
    f = ph.Frame(c, (0, 3), (4.4, 6.6), box=(0, 0, 12.2, 5.0))
    line = [(x, balance(x, 4 * x)) for x in [0.09 * (3 / 0.09) ** (k / 80) for k in range(81)]]
    assert abs(line[0][1] - 6.6) < 0.05
    c.path([f(0, 4.4), f(3, 4.4), *[f(*p) for p in reversed(line)], f(line[0][0], 6.6), f(0, 6.6)], closed=True, color=None, fill=tint(ACID, 0.88), layer=BACK)
    c.path([f(line[0][0], 6.6), *[f(*p) for p in line], f(3, 6.6)], closed=True, color=None, fill=tint("#0F6868", 0.86), layer=BACK)
    f.axes(None, None, xticks=[0, 0.5, 1, 1.5, 2, 2.5, 3], yticks=[4.5, 5.0, 5.5, 6.0, 6.5])
    c.path([f(*p) for p in line], color="ink", width=1.6)
    for x in (0.5, 1, 2):
        p = f(x, balance(x, 4 * x))
        c.points([p], color=ACID, r=3.6)
        c.text(p, STRUT + f"pH {balance(x, 4 * x):.1f}", pos="above right", gap=3)
    c.text(f(2.15, 6.1), STRUT + "over the line: more comes than goes")
    c.text(f(0.95, 4.65), STRUT + "under the line: more goes than comes")
    c.text((0.1, 5.4), STRUT + "pH", pos="right", gap=0)
    c.text((6.1, -0.95), STRUT + "calcium in the water, mmol/L (with four times as much phosphate)")
    c.view(-0.95, 12.5, -1.2, 5.65)
