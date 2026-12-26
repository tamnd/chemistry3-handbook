"""T1, Chapter 6, Section 6. The chart of moist air grows in four steps."""

from _t1 import page
from _t1_06 import at_percent, chart, dot, words

from chb.figlib import FULL, figure

H = 3.6
STEPS = (((), "1. two axes"), ((100,), "2. the line of 100 \\%"), ((100, 70, 50, 30), "3. the other lines"), ((100, 70, 50, 30), "4. a point"))


@figure("t1-06-chart-in-four-steps", size=(FULL, H), kind="graph",
        alt="Four small charts. The first has two axes: the temperature from 0 to 40 degrees Celsius, and the grams of water for 1 kilogram of dry air from 0 to 30. The second has the bent line of 100 percent. The third has also the lines of 70, 50 and 30 percent. The fourth has a point at 25 degrees and 11.9 grams, between the lines of 50 and 70 percent, with a dashed line to each axis.")
def way(c):
    page(c, FULL, H)
    for k, (percents, name) in enumerate(STEPS):
        x, y = 1.1 + 6.75 * (k % 2), 5.25 - 4.45 * (k // 2)
        at = chart(c, (x, y, x + 4.75, y + 2.75), percents, xticks=(0, 10, 20, 30, 40), yticks=(0, 10, 20, 30), labels=False)
        words(c, x + 0.35, y + 3.28, name, pos="right", gap=0)
        if k == 0:
            words(c, x + 4.6, y + 0.28, "temperature, °C", pos="left", colour="mutedtext")
            words(c, x + 0.15, y + 2.45, "water, g/kg", pos="right", colour="mutedtext")
        if k == 3:
            p = at(25, at_percent(25, 60))
            c.segment(at(25, 0), p, color="ink", width=0.8, dash="dashed")
            c.segment(at(0, at_percent(25, 60)), p, color="ink", width=0.8, dash="dashed")
            dot(c, p)
            words(c, *at(5.5, 14.2), f"{at_percent(25, 60):.1f}")
