"""F1, Chapter 12, fig:apx-proportional. Four laws of chemistry, each with the straight line that proportional thinking makes of it."""

import math

from _f1_12 import EXACT, SHORT, K

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

T0, BARRIER, R = 298.15, 50000.0, 8.314462618
SLOPE = BARRIER / (R * T0 ** 2)


def rate(d):
    return math.exp(BARRIER / R * (1 / T0 - 1 / (T0 + d)))


assert round(100 * (1 - math.exp(-100 * K))) == 39 and round(100 * 100 * K) == 50 and round(rate(40), 1) == 10.9 and round(1 + 40 * SLOPE, 1) == 3.7
PANELS = (("(a)", "decayed, percent", "days", 300, 110, (0, 100, 200, 300), (0, 50, 100), lambda t: 100 * (1 - math.exp(-K * t)), lambda t: 100 * K * t),
          ("(b)", "mass, times", "edge larger by, percent", 100, 8.6, (0, 50, 100), (0, 2, 4, 6, 8), lambda x: (1 + x / 100) ** 3, lambda x: 1 + 3 * x / 100),
          ("(c)", "rate, times", "warmer by, °C", 40, 11.6, (0, 20, 40), (0, 5, 10), rate, lambda d: 1 + SLOPE * d),
          ("(d)", "volume, percent", "extra pressure, bar", 3, 110, (0, 1, 2, 3), (0, 50, 100), lambda p: 100 / (1 + p), lambda p: 100 * (1 - p)))


@figure("f1-12-proportional-to-all", size=(FULL, 3.55), kind="graph",
        alt="Four graphs, each with a green curve and a red-brown tangent at its start. The decayed share bends below its line and stays under 100 percent. "
            "The mass of a cube reaches 8 where the line has 4. The rate reaches 11 where the line has 3.7. The volume of a gas under more pressure "
            "bends above its line and never reaches zero, where the line hits zero at one bar extra.")
def proportional(c):
    for n, (name, up, right, xmax, ymax, xt, yt, law, straight) in enumerate(PANELS):
        x, y = 12.4 * (n % 2), 8.4 * (1 - n // 2)
        f = ph.Frame(c, (0, xmax), (0, ymax), box=(x, y, x + 8.6, y + 5.0))
        f.axes("", "", "", "", xticks=xt, yticks=yt, over=0.25)
        end = xmax
        for k in range(400):                    # the straight line stops at the edge of the frame
            if not 0 <= straight(xmax * k / 400) <= ymax:
                end = xmax * k / 400
                break
        c.curve(f.fn(straight, 0, end), color=SHORT, width=1.5, dash="dashed")
        c.curve(f.fn(law, 0, xmax), color=EXACT, width=1.9)
        c.text((x - 0.9, y + 5.75), f"{name} {up}", pos="right", gap=0)
        c.text((x + 4.3, y - 1.35), right, pos="center")
