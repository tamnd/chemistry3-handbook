"""T1, Chapter 6, for a problem. One room at three times, with its thermometer. The two unknown percentages are not printed."""

from _t1 import page
from _t1_06 import METAL, panel, rect, thermometer, tint, words

from chb.figlib import FULL, figure

H = 2.5
TIMES = (("a usual day", 20, "50 \\%"), ("a night without heating", 16, "?"), ("sun on the windows", 24, "?"))


@figure("t1-06-problem-museum", size=(FULL, H), kind="drawing",
        alt="Three pictures of one room of a museum with a painting on the wall and a thermometer. On a usual day it has 20 degrees Celsius and 50 percent. In a night without heating it has 16 degrees, and with the sun on the windows 24 degrees. There a question mark stands in place of the percentage.")
def way(c):
    page(c, FULL, H)
    for k, (name, t, percent) in enumerate(TIMES):
        x = 0.25 + 4.4 * k
        panel(c, x, 0.3, x + 4.15, 6.0, name)
        rect(c, x + 0.5, 2.6, x + 2.5, 4.7, width=1.6, fill="white")
        c.path([(x + 0.62, 2.72), (x + 1.15, 3.7), (x + 1.45, 3.2), (x + 1.8, 3.95), (x + 2.38, 2.72)], closed=True, width=0.9, fill=tint("#4D7C0F", 0.6))
        c.circle((x + 2.05, 4.3), 0.17, width=0.8, fill=tint("#F59F00", 0.4))
        thermometer(c, x + 3.35, 2.55, 2.1, (t - 5) / 25)
        c.segment((x + 0.3, 2.1), (x + 3.85, 2.1), color=METAL, width=1.0)
        words(c, x + 3.35, 1.6, f"{t} °C")
        words(c, x + 1.5, 1.6, percent)
        words(c, x + 1.5, 1.05, "relative humidity", colour="mutedtext")
