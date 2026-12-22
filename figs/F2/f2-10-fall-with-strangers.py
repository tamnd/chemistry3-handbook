"""F2, Chapter 10, fig:mel-fall. The end of the melting of benzoic acid against the share of strangers: the full law and the straight line."""

from _f2_04 import PUSH
from _f2_10 import BENZOIC, GAS, MELT, ZERO, ends_at

from chb.figlib import WIDE, figure
from chb.figlib import physics as ph

T0, HEAT = BENZOIC
SLOPE = GAS * T0 * T0 / HEAT / 100       # K for one percent
assert round(SLOPE, 2) == 0.72


@figure("f2-10-fall-with-strangers", size=(WIDE, 2.9), aspect="auto", kind="graph",
        alt="The temperature at which the last crystal of benzoic acid goes, against the share of strangers from 0 to 10 percent. The curve falls almost straight from 122.4 "
            "degrees Celsius: 121.6 at 1 percent, 120.9 at 2, 118.7 at 5 and 114.9 at 10 percent. A dashed straight line runs close above it.")
def fall(c):
    f = ph.Frame(c, (0, 10), (112, 124))
    f.axes(r"\text{strangers in the melt / \%}", r"\text{last crystal gone at / °C}", xticks=[0, 2, 4, 6, 8, 10], yticks=[112, 114, 116, 118, 120, 122, 124], over=(0.3, 0.5))
    f.curve(lambda x: T0 - ZERO - SLOPE * x, 0, 10, color=PUSH, dash="dashed", width=1.0)
    f.curve(lambda x: ends_at(BENZOIC, x / 100), 0, 10, color=MELT, width=1.6)
    for x in (1, 2, 5, 10):
        y = ends_at(BENZOIC, x / 100)
        f.point(x, y, color=MELT, r=2.8)
        c.text(f(x, y), f"{y:.1f}", pos="below left" if x > 2 else "above right", color=MELT, gap=2)
