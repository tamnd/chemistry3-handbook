"""S13, Chapter 4, fig:iso-spectrum-neon. The mass spectrum of neon from the air."""

from _s13 import page
from _s13_04 import ISO, bars

from chb.figlib import FULL, figure

assert [s for *_, s in ISO["Ne"]] == [90.48, 0.27, 9.25] and round(sum(s for *_, s in ISO["Ne"]), 2) == 100


@figure("s13-04-spectrum-neon", size=(FULL, 2.4), kind="graph",
        alt="A graph with the mass from 19 to 23 u along the bottom and the share of the atoms from 0 to 100 percent upward. A tall bar at 19.99 "
            "has 90.48 percent, a bar at 20.99 is so low that it is only a line, 0.27 percent, and a bar at 21.99 has 9.25 percent.")
def neon(c):
    page(c, FULL, 2.4)
    bars(c, "Ne", (2.4, 1.2, 12.0, 5.2), 19, 23, range(19, 24), labels=["90.48", "0.27", "9.25"], w=0.5)
    c.text((2.4, 5.65), "share of the atoms, percent", pos="right", gap=0)
