"""A1, Chapter 11, fig:cal-bracket. A sample between the standards, and one beyond them where the real curve has left the line."""

from _a1_11 import A, ANALYTE, C, RIGHT, STRUT, WRONG, dots, page, plot

from chb.figlib import FULL, figure


def real(v):
    return 0.05 * v - (0.0015 * (v - 10) ** 2 if v > 10 else 0)


IN, OUT = 4.6, 17.0
FOUND = real(OUT) / 0.05
assert round(FOUND, 1) == 15.5 and round(real(OUT), 3) == 0.777


@figure("a1-11-bracket-not-reach", size=(FULL, 2.7), aspect="auto", kind="graph",
        alt="A line with six glasses from 0 to 10 milligrams per litre, drawn on with dashes to 20. After 10 the real curve bends away below the line. The sample at 4.6 is read right. The sample with 17 "
            "gives a signal that the line reads as 15.5.")
def reach(c):
    page(c, FULL, 2.7)
    f = plot(c, (1.15, 1.3, 13.1, 6.0), (0, 20.4), (0, 1.05), range(0, 21, 2), (0, 0.2, 0.4, 0.6, 0.8, 1.0), "mg/L", "signal")
    c.polygon([tuple(f(0, 0)), tuple(f(10, 0)), tuple(f(10, 1.05)), tuple(f(0, 1.05))], fill="#EAF4F3", color=None)
    c.text(tuple(f(5, 0.97)), STRUT + "here the line was tested", color=RIGHT)
    f.curve(lambda t: 0.05 * t, 0, 10, color="ink", width=1.3)
    f.curve(lambda t: 0.05 * t, 10, 20.4, color="muted", width=1.2, dash="dashed")
    f.curve(real, 10, 20.4, color=WRONG, width=2.0)
    dots(f, C, A)
    c.path([tuple(f(0, 0.23)), tuple(f(IN, 0.23)), tuple(f(IN, 0))], color=ANALYTE, width=1.3, arrow="->")
    y = real(OUT)
    c.path([tuple(f(0, y)), tuple(f(FOUND, y)), tuple(f(FOUND, 0))], color=WRONG, width=1.3, arrow="->")
    c.path([tuple(f(FOUND, y)), tuple(f(OUT, y)), tuple(f(OUT, 0))], color="muted", width=1.0, dash="dashed")
    c.text(tuple(f(18.9, 1.0) + (-0.35, 0)), STRUT + "the line", pos="left", color="mutedtext")
    c.text(tuple(f(18.6, 0.70)), STRUT + "the real curve", color=WRONG)
    c.text(tuple(f(FOUND - 0.2, 0.18)), STRUT + "found 15.5", pos="left", color=WRONG)
    c.text(tuple(f(OUT + 0.2, 0.18)), STRUT + "real 17.0", pos="right", color="mutedtext")
    c.text(tuple(f(IN + 0.2, 0.06)), STRUT + "4.6", pos="right", color=ANALYTE)
