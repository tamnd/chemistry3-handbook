"""P3, Chapter 6, fig:gib-four-cases. The change of the Gibbs energy against the temperature for the four pairs of signs."""

from _p3_06 import COLD, FREE, GREY, HEAT, MATTER, WORK, area, page, ph, say

from chb.figlib import FULL, figure

H = 3.2
CASES = ((45, 0.15, HEAT, "solid", "runs when it is warm"), (-40, -0.1, COLD, "solid", "runs when it is cold"), (30, -0.06, MATTER, "dashed", "never runs"),
         (-15, 0.06, WORK, "dashed", "runs at each $T$"))                       # kJ and kJ/K
assert round(45 / 0.15) == 300 and round(40 / 0.1) == 400


@figure("p3-06-four-cases", size=(FULL, H), kind="graph",
        alt="Four straight lines of delta G against the temperature from 0 to 500 kelvin. One starts above zero and falls through zero at 300 kelvin. One starts below zero and climbs through zero "
            "at 400 kelvin. One starts above zero and climbs. One starts below zero and falls. The half of the plane below zero is shaded.")
def cases(c):
    page(c, FULL, H)
    f = ph.Frame(c, (0, 500), (-65, 65), box=(1.0, 0.45, 8.6, 7.35))
    area(c, f, [(0, -65), (500, -65), (500, 0), (0, 0)], FREE, 0.9)
    f.axes("T", r"\Delta G", "K", "kJ", xticks=(100, 200, 300, 400, 500), yticks=(-50, 0, 50), over=0.25, grid=False, xat=0)
    for h, s, col, dash, words in CASES:
        g = lambda t, h=h, s=s: h - s * t
        f.curve(g, 0, 500, color=col, dash=dash)
        y = f(500, g(500))[1]
        signs = rf"$\Delta H {'>' if h > 0 else '<'} 0,\ \Delta S {'>' if s > 0 else '<'} 0$"
        say(c, 8.75, y + 0.23, signs, col, "right", gap=0)
        say(c, 8.75, y - 0.23, words, col, "right", gap=0)
        if h * s > 0:
            c.circle(f(h / s, 0), 0.11, color=col, fill="white", width=1.3)
    say(c, *f(135, -55), "the change can run", FREE)
    say(c, *f(330, 57), "it cannot run by itself", GREY)
