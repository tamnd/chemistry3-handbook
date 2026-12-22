"""F2, Chapter 8, fig:dis-when-simple-is-enough. The share of the lower-boiling liquid in the first vapour over equal parts, against the distance of the two boiling points."""

from _f2_08 import in_vapour

from chb.figlib import WIDE, figure
from chb.figlib import physics as ph

T0 = 330.0                                                      # K, the lower boiling point
PAIRS = ((8.35, 1.33 / 2.33, "two pentanes"), (30.4, 2.5 / 3.5, "benzene and toluene"))
for gap, share, _ in PAIRS:
    assert abs(in_vapour(0.5, T0, T0 + gap) - share) < 0.02
assert round(100 * in_vapour(0.5, T0, T0 + 80)) == 92 and round(100 * in_vapour(0.5, T0, T0 + 120)) == 97


@figure("f2-08-when-simple-is-enough", size=(WIDE, 2.6), kind="graph",
        alt="A curve from 50 percent at no difference to 99 percent at 150 degrees. Two points lie on it: two pentanes, 8 degrees apart, 57 percent, and benzene and toluene, 30 degrees apart, "
            "71 percent. At 80 degrees apart the curve is at 92 percent.")
def simple(c):
    f = ph.Frame(c, (0, 158), (45, 104), box=(0, 0, 8.4, 4.6))
    f.axes("", "", "°C", "", xticks=(0, 50, 100, 150), yticks=(50, 60, 70, 80, 90, 100), xticklabels=("0", "50", "100", "150"), yticklabels=("50", "60", "70", "80", "90", "100"))
    c.text(f(0, 104) + (0.2, 0.3), "first vapour, \\%", pos="right")
    c.text(f(158, 45) + (0, -0.75), "distance of the boiling points, °C", pos="left")
    c.helper(f(0, 100), f(158, 100))
    c.curve([f(g, 100 * in_vapour(0.5, T0, T0 + g)) for g in range(0, 151, 3)], color="series1", width=1.4)
    for gap, share, name in PAIRS:
        c.circle(f(gap, 100 * share), 0.11, fill="series2", color="series2", width=0.5)
        c.text(f(gap, 100 * share) + (0.15, -0.05), name, pos="right", color="series2")
