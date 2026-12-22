"""F3, Chapter 3, fig:sca-counts-of-magnesium. A share of the results is a share of the area."""

from _f3_03 import COUNTS, READ, bars, percent, tint

from chb.figlib import WIDE, figure
from chb.figlib import physics as ph

INSIDE = range(66, 71)
assert sum(COUNTS[k] for k in INSIDE) == 65 and sum(COUNTS[k] for k in range(60, 66)) == 21
assert sum(COUNTS[k] for k in range(71, 83)) == 14


@figure("f3-03-counts-of-magnesium", size=(WIDE, 2.3), aspect="auto", kind="graph",
        alt="The histogram of the 100 results. The five bars from 0.066 to 0.070 percent are dark and hold 65 results. "
            "The light bars on their left hold 21, and the light bars on their right hold 14.")
def counts_of_magnesium(c):
    f = ph.Frame(c, (60.5, 83.5), (0, 16))
    ticks = [62, 66, 70, 74, 78, 82]
    f.axes("x", "", r"\%", "", xticks=ticks, xticklabels=[percent(t) for t in ticks], yticks=[0, 5, 10, 15], grid=False,
           over=(0.3, 0.4))
    c.text(f(60.8, 16), "how many", pos="right", gap=0)
    bars(f, COUNTS, k=0.82)
    bars(f, {k: COUNTS[k] for k in INSIDE}, k=0.3)
    c.polygon([f(67.1, 3.9), f(68.9, 3.9), f(68.9, 6.1), f(67.1, 6.1)], fill="white", color=READ, width=0.5)
    c.text(f(68, 5), "65")
    c.text(f(62.6, 8.2), "21")
    c.text(f(73.2, 8.2), "14")
