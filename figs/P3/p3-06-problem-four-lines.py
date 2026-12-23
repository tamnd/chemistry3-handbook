"""P3, Chapter 6, fig:gib-problem-four-lines. Four lines of the Gibbs energy against the temperature, for a problem."""

from _p3_06 import BAG, GREY, RUST, page, ph, say

from chb.figlib import FULL, figure

H = 3.2
LINES = (("C", RUST, "#B45309"), ("A", BAG, "#0E7490"), ("D", (-98.1, 62.9), "#7C3AED"), ("B", (142.7, -68.8), "#334155"))


@figure("p3-06-problem-four-lines", size=(FULL, H), kind="graph",
        alt="Four straight lines from 0 to 500 kelvin with the letters A to D. Line C starts at minus 412 kilojoules and climbs a little. Line A starts at plus 26 and falls through zero near 236 kelvin. Line D starts at "
            "minus 98 and falls. Line B starts at plus 143 and climbs. A dashed line marks 25 degrees Celsius.")
def four(c):
    page(c, FULL, H)
    f = ph.Frame(c, (0, 500), (-450, 200), box=(1.3, 0.45, 11.6, 7.35))
    f.axes("T", r"\Delta G^\circ", "K", "kJ", xticks=(100, 200, 300, 400, 500), yticks=(-400, -300, -200, -100, 0, 100, 200), over=0.25, grid=False, xat=-450)
    c.segment(f(0, 0), f(500, 0), color=GREY, width=0.6)
    c.segment(f(298.15, -450), f(298.15, 200), color=GREY, width=0.7, dash="dashed")
    say(c, *f(298.15, -300), "25 °C", "mutedtext", "right", gap=4)
    for n, (h, s), col in LINES:
        g = lambda t, h=h, s=s: h - s * t / 1000
        f.curve(g, 0, 500, color=col)
        say(c, *f(120, g(120)), n, col, "above", gap=4, size="large")
