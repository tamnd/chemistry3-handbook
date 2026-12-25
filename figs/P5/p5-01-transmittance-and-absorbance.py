"""P5, Chapter 1, fig:wlt-transmittance-and-absorbance. Three invented lines, as a share and as an absorbance."""

from _p5_01 import FULL, JUMP, SHAKE, Frame, base, figure, gauss, page, say, says

H = 3.5
LINES = ((0.18, 0.1), (0.48, 0.3), (0.78, 3.0))


def absorbance(x):
    return sum(a * gauss(x, m, 0.05) for m, a in LINES)


@figure("p5-01-transmittance-and-absorbance", size=(FULL, H), kind="graph",
        alt="Two curves over the same axis with lines at the same three places. Above, the share that passes hangs down to 0.79, to 0.50 and to nearly 0. Below, the absorbance stands up to 0.1, 0.3 and 3.")
def draw(c):
    page(c, FULL, H)
    f, g = Frame(c, (0, 1), (0, 1.05), (1.0, 5.0, 12.9, 7.7)), Frame(c, (0, 1), (0, 3.2), (1.0, 0.95, 12.9, 3.75))
    f.axes("", "", xticks=(), yticks=(0, 0.5, 1), over=(0.3, 0.2))
    g.axes("", "", xticks=(), yticks=(0, 1, 2, 3), over=(0.3, 0.2))
    f.curve(lambda x: 10 ** -absorbance(x), 0, 1, color=JUMP, width=1.6)
    g.curve(absorbance, 0, 1, color=SHAKE, width=1.6)
    for place, a in LINES:
        c.segment(f(place, 10 ** -a), g(place, a), color="muted", width=0.6, dash="dashed")
        say(c, *(f(place + 0.035, 10 ** -a if a < 1 else 0.1)), f"{10 ** -a:.2f}" if a < 1 else "0.001", color=JUMP)
        say(c, *(g(place + 0.04, a if a > 1 else a + 0.25)), f"{a:g}", color=SHAKE)
    say(c, 1.0, 8.35, "share that passes, $I/I_0$", color=JUMP)
    say(c, 1.0, 4.4, "absorbance, $A$", color=SHAKE)
    say(c, 13.4, 0.45, "more energy", pos="left", color="mutedtext")
    says(c, 13.4, 8.35, "invented")
