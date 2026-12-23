"""Q1, Chapter 9, fig:nud-parabola. The lowest level of hydrogen against the field."""

from _q1_09 import GREY, INK, KINETIC, NEAR, TOTAL, frame, line, page, second, text

from chb.figlib import figure

H = 2.8
shift = lambda f: -second(0) * f * f - second(1) * f ** 4          # hartree
A = 0.01
assert round(1000 * shift(A), 2) == -0.23 and abs(shift(2 * A) / shift(A) - 4) < 0.05


@figure("q1-09-shift-is-a-square", size=(NEAR, H), kind="graph",
        alt="A graph of the change of the energy in thousandths of a hartree against the field F from -0.025 to 0.025. It is a parabola that opens downward with its top at zero. At F = 0.01 the level has gone down by one part, at 0.02 by four parts.")
def square(c):
    page(c, NEAR, H)
    f = frame(c, (-0.025, 0.025), (-1.5, 0.2), (1.9, 1.1, 10.6, 6.2))
    f.axes("F", r"\Delta E", "", r"10^{-3}\,E_\mathrm{h}", xticks=[-0.02, -0.01, 0, 0.01, 0.02], yticks=[-1.5, -1, -0.5, 0], over=0.2)
    c.segment(f(-0.025, 0), f(0.025, 0), color=GREY, width=1.1, dash="dashed")
    line(c, f, lambda x: 1000 * shift(x), -0.025, 0.025, TOTAL, 2.0)
    for x, words in ((A, "1"), (2 * A, "4")):
        c.arrow(f(x, 0), f(x, 1000 * shift(x)), color=KINETIC, width=1.5)
        text(c, *f(x, 500 * shift(x)), words, INK, "right", gap=4)
    text(c, *f(0, -0.75), "$-\\frac94F^2$", INK)
