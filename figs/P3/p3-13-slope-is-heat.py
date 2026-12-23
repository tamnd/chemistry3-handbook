"""P3, Chapter 13, fig:sqz-slope-is-heat. Two tangents on the curve of the ammonia constant."""

from _p3_13 import HOT, LEAF, R, ROSE, SKY, T25, ammonia_heat, dot, lines, lnK, note, page, ph

from chb.figlib import FULL, figure

COLOURS = "real"
GRID = [298.15 + k * (800 - 298.15) / 200 for k in range(201)]
S1, S2 = (-1000 * ammonia_heat(T) / R for T in (T25, HOT))
assert round(S1) == 11041 and round(S2) == 12718


@figure("p3-13-slope-is-heat", size=(FULL, 3.3), kind="graph",
        alt="The logarithm of K of the ammonia reaction against 1000 over T, nearly a straight line from minus 12 at 800 K to "
            "plus 13 at 298 K. A thin straight line touches it at 25 degrees Celsius with the slope 11,041 K, and another at "
            "450 degrees Celsius with 12,718 K.")
def slope_is_heat(c):
    page(c, FULL, 3.3)
    f = ph.Frame(c, (1.2, 3.6), (-13, 17), box=(1.6, 1.05, 12.6, 7.4))
    f.axes("1000/T", "\\ln K", "K^{-1}", "", xticks=(1.5, 2.0, 2.5, 3.0, 3.5), yticks=(-10, -5, 0, 5, 10, 15), yticklabels=("−10", "−5", "0", "5", "10", "15"))
    c.segment(f(1.2, 0), f(3.6, 0), width=0.7)
    f.curve(([1000 / T for T in GRID], [lnK(T) for T in GRID]), color=LEAF, width=2.0)
    for T, s, colour in ((T25, S1, SKY), (HOT, S2, ROSE)):
        u, y = 1000 / T, lnK(T)
        m = s / 1000
        a, b = (1.22, 3.5) if T < 400 else (1.22, 3.2)
        c.path([f(a, y + m * (a - u)), f(b, y + m * (b - u))], color=colour, width=0.9)
        dot(c, f(u, y), colour)
    lines(c, f(2.2, 14.0), ("25 °C: slope 11 041 K", "$\\Delta H^\\circ = -91.8$ kJ/mol"), color=SKY)
    note(c, f(1000 / T25, lnK(T25)), f(2.62, 13.4), "", pos="left")
    lines(c, f(1.95, -8.0), ("450 °C: slope 12 718 K", "$\\Delta H^\\circ = -105.7$ kJ/mol"), color=ROSE, pos="right", gap=2)
    note(c, f(1000 / HOT, lnK(HOT)), f(1.94, -8.6), "", pos="right")
