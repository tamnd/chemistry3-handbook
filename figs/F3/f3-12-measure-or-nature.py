"""F3, Chapter 12, fig:awt-measure-or-nature. For seven elements: the usual scatter of one measurement and the width of the
interval of the table, both in atomic weight, on a logarithmic axis. The scatter of delta is from refs/usgsranges2002.yaml, the
intervals are those of elements.yaml, and the step for one per mill is computed from the shares of refs/nistisotopes2015.yaml."""

import math

from _f3_12 import HEAVY, LIGHT, WEIGHT, bottom_axis

from chb.figlib import WIDE, figure
from chb.figlib import physics as ph

# symbol: share of the counted isotope, distance of the two masses in u, usual scatter of delta in permil (one standard deviation)
DATA = {"H": (0.000155736, 1.0062767, 1.0), "Li": (0.9241, 1.0008815, 1.0), "B": (0.801, 0.9963684, 1.0),
        "C": (0.0107, 1.0033548, 0.1), "N": (0.00364, 0.9970349, 0.1), "O": (0.00205, 2.0042454, 0.1),
        "S": (0.0425, 1.9957957, 0.2)}
POINTS = {s: (x * (1 - x) * dm * u / 1000, float(WEIGHT[s]["interval"][1]) - float(WEIGHT[s]["interval"][0]))
          for s, (x, dm, u) in DATA.items()}
TIMES = {s: b / a for s, (a, b) in POINTS.items()}
assert min(TIMES, key=TIMES.get) == "B" and 90 < TIMES["B"] < 100 and max(TIMES, key=TIMES.get) == "N" and 2200 < TIMES["N"] < 2500
assert 1700 < TIMES["H"] < 1740


@figure("f3-12-measure-or-nature", size=(WIDE, 2.6), aspect="auto", kind="graph",
        alt="Seven rows for hydrogen, lithium, boron, carbon, nitrogen, oxygen and sulfur over a logarithmic axis from a ten "
            "millionth to a tenth. In each row a left dot, the scatter of one measurement, and a right dot, the width in "
            "nature, are joined by a line. For boron the two dots are a factor of 94 apart, for nitrogen 2400.")
def measure_or_nature(c):
    log = math.log10
    n = len(POINTS)
    f = ph.Frame(c, (-7, -1), (0, n))
    bottom_axis(c, f, range(-7, 0), [f"10^{{{k}}}" for k in range(-7, 0)])
    for k, (s, (a, b)) in enumerate(POINTS.items()):
        y = n - k - 0.5
        c.text(f(-7.12, y), s, pos="left", gap=0)
        c.path([f(log(a), y), f(log(b), y)], color="muted", width=1.0)
        c.point(f(log(a), y), color=LIGHT, r=3.0)
        c.point(f(log(b), y), color=HEAVY, r=3.0)
        t = TIMES[s]
        c.text(f((log(a) + log(b)) / 2, y + 0.27), f"{round(t, -2) if t > 150 else round(t):,.0f} times", size="footnotesize")
    c.text(f(-6.9, n + 0.4), "one measurement", pos="right", gap=0, color=LIGHT)
    c.text(f(-3.5, n + 0.4), "width in nature", pos="right", gap=0, color=HEAVY)
    c.text(f(-3.5, -1.15), "in units of the atomic weight")
