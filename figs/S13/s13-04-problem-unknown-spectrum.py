"""S13, Chapter 4, fig:iso-problem-unknown-spectrum. A problem: which element has these two bars?"""

from _s13 import page
from _s13_04 import ISO, bars

from chb.figlib import FULL, figure

assert [a for a, *_ in ISO["Cu"]] == [63, 65]


@figure("s13-04-problem-unknown-spectrum", size=(FULL, 2.2), kind="graph",
        alt="The mass spectrum of a metal without a name, from 62 to 66 u. One bar at 62.93 has 69.15 percent and one at 64.93 has 30.85 percent.")
def unknown(c):
    page(c, FULL, 2.2)
    bars(c, "Cu", (2.4, 1.2, 12.0, 4.6), 62, 66, range(62, 67), labels=["69.15", "30.85"], w=0.5)
    c.text((2.4, 5.1), "share of the atoms, percent", pos="right", gap=0)
