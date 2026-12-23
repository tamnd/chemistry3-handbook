"""P3, Chapter 6, fig:gib-problem-pressed-ice. Ice and water at -1 °C against the pressure, for a problem."""

from _p3_06 import GREY, WORK, page, ph, say

from chb.figlib import WIDE, figure

H = 3.0
COLD_BLUE = "#0E7490"
water = lambda p: 18.02e-6 * (p - 1) * 1e5
ice = lambda p: -22.0 + 19.65e-6 * (p - 1) * 1e5
P0 = 1 + 22.0 / (1.63e-6 * 1e5)
assert round(P0) == 136 and abs(ice(P0) - water(P0)) < 1e-9


@figure("p3-06-problem-pressed-ice", size=(WIDE, H), kind="graph",
        alt="The Gibbs energy of ice and of water at minus 1 degree Celsius against the pressure up to 250 bar. Both lines climb. The line of ice starts 22 joules below the line of water, is steeper, and crosses it.")
def pressed(c):
    page(c, WIDE, H)
    f = ph.Frame(c, (0, 250), (-50, 500), box=(1.1, 0.6, 9.0, 6.8))
    f.axes("p", "G", "bar", "J", xticks=(0, 50, 100, 150, 200, 250), yticks=(0, 100, 200, 300, 400, 500), over=0.25, grid=False, xat=-50)
    c.segment(f(0, 0), f(250, 0), color=GREY, width=0.6)
    f.curve(water, 1, 250, color=WORK, width=1.2)
    f.curve(ice, 1, 250, color=COLD_BLUE, width=1.2)
    say(c, *f(251, ice(250)), "ice", COLD_BLUE, "above right", gap=2)
    say(c, *f(251, water(250)), "water", WORK, "below right", gap=2)
    say(c, *f(12, -27), r"ice: $-22.0$ J at 1 bar", COLD_BLUE, "right", gap=4, size="footnotesize")
