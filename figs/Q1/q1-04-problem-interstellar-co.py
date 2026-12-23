"""Q1, Chapter 4, fig:vib-problem-interstellar-co. The numbers of CO molecules with J = 1 for each one with J = 0, and with J = 2 for each one with J = 1."""

from _q1_04 import H as PLANCK, KB, KINETIC, LINES, MOST, PLUS, frame, math, page, text

from chb.figlib import figure

H = 2.8
T1, T2 = (PLANCK * f * 1e6 / KB for _, f in LINES[:2])
one = lambda t: 3 * math.exp(-T1 / t)
two = lambda t: 5 / 3 * math.exp(-T2 / t)
assert round(T1, 2) == 5.53 and round(T2, 2) == 11.06 and round(T1 / math.log(2), 1) == 8.0 and abs(one(T1 / math.log(2)) - 1.5) < 1e-9


@figure("q1-04-problem-interstellar-co", size=(MOST, H), kind="graph",
        alt="Two curves against the temperature from 0 to 30 kelvin. The number for J = 1 and J = 0 climbs from zero over 1 at 5 kelvin to 2.5 at 30. The number for J = 2 and J = 1 stays lower and reaches 1.15 at 30 kelvin.")
def ratios(c):
    page(c, MOST, H)
    f = frame(c, (0, 30), (0, 2.75), (1.15, 0.95, 10.8, 6.1))
    f.axes(r"\mathrm{temperature}", r"\mathrm{molecules\ for\ each\ one\ below}", r"\mathrm{K}", xticks=(0, 5, 10, 15, 20, 25, 30), yticks=(0, 0.5, 1, 1.5, 2, 2.5), over=(0.05, 0.25))
    f.curve(one, 0.4, 30, color=PLUS, width=1.9)
    f.curve(two, 0.4, 30, color=KINETIC, width=1.9, dash="dashed")
    text(c, *f(19, 1.88), "$J = 1$ for each $J = 0$", PLUS, "right", gap=0)
    text(c, *f(19, 0.62), "$J = 2$ for each $J = 1$", KINETIC, "right", gap=0)
