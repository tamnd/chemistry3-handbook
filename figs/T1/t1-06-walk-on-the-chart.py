"""T1, Chapter 6, Section 6. Air of 30 °C and 70 percent is brought to 10 °C. The moving figure is interactive/vap-walk."""

from _t1 import page
from _t1_06 import ENERGY, WATER, at_percent, chart, dew, dot, drop, p_star, words

from chb.figlib import FULL, figure

H = 3.6
T, W, END = 30, at_percent(30, 70), 10
DEW = dew(0.7 * p_star(30))
LEFT = at_percent(END, 100)
assert (f"{W:.1f}", f"{LEFT:.1f}", f"{DEW:.1f}") == ("18.8", "7.6", "23.9")


@figure("t1-06-walk-on-the-chart", size=(FULL, H), kind="graph",
        alt="The chart of moist air with one road. It begins at 30 degrees Celsius and 70 percent, at the height of 18.8 grams, goes level to the left until 23.9 degrees, turns at the line of 100 percent and goes down along it to 10 degrees and 7.6 grams. An upright bar at the right shows the difference: 11.2 grams of water leave each kilogram of dry air.")
def way(c):
    page(c, FULL, H)
    at = chart(c, (1.45, 1.35, 12.3, 8.05), (100, 70, 50, 30, 10), xticks=range(0, 41, 10))
    p, q = at(T, W), at(END, LEFT)
    c.path([p, at(DEW, W), *(at(DEW - (DEW - END) * k / 40, at_percent(DEW - (DEW - END) * k / 40, 100)) for k in range(1, 41))], color=ENERGY, width=2.4,
           arrow="->")
    c.segment(q, at(34, LEFT), color="muted", width=0.8, dash="dashed")
    c.segment(p, at(34, W), color="muted", width=0.8, dash="dashed")
    c.path([at(33.4, W), at(33.4, LEFT)], color=WATER, width=1.8, arrow="<->")
    dot(c, p, "ink", 0.11)
    dot(c, q, ENERGY, 0.11, "white")
    words(c, *at(30.6, W + 1.2), "30 °C, 70 \\%", pos="right", colour="ink", halo=True)
    words(c, *at(9.6, LEFT + 1.0), "10 °C", pos="left", colour="ink")
    words(c, *at(33.0, 11.2), ["11.2 g of water", "leave 1 kg", "of dry air"], pos="left", colour=WATER, halo=True)
    drop(c, *at(23.6, 11.5), 0.13)
    drop(c, *at(22.4, 10.2), 0.13)
