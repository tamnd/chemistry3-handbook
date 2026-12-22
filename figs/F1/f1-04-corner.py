"""F1, Chapter 4, fig:slo-corner. Ice in water on a heater: a temperature with a corner, where no single slope exists."""

from _f1_04 import MELTED, OTHER, SLOPE, SUGAR, WARMING

from chb.figlib import WIDE, figure
from chb.figlib import physics as ph


@figure("f1-04-corner", size=(WIDE, 2.4), aspect="auto", kind="graph",
        alt="The temperature of ice and water on a heater against the time. It stays at 0 degrees Celsius for 5.6 minutes "
            "while the ice melts. Then it rises on a straight line by 7.2 degrees per minute. Where the two lines meet "
            "there is a corner, marked with a circle.")
def corner(c):
    ph.plot_frame(c, 0, 10, -5, 32, x="t", y=r"\text{temperature}", xunit="min", yunit=r"{}^{\circ}C", xticks=range(0, 11, 2),
                  yticks=(0, 10, 20, 30))
    top = WARMING * (9.7 - MELTED)
    c.curve([(0, 0), (MELTED, 0), (9.7, top)], color=SUGAR, width=1.6)
    c.points([(MELTED, 0)], color="ink", r=3)
    c.label((2.8, 0), r"\text{slope }0", pos="above", color=OTHER, gap=5)
    c.label((7.6, WARMING * (7.6 - MELTED)), rf"\text{{slope }}{WARMING:.1f}\,\mathrm{{K/min}}", pos="left", color=SLOPE, gap=14)
    c.text((MELTED, 0), "here the last ice melts", pos="below right", gap=5)
