"""P5, Chapter 1, fig:wlt-strong-red-weak-blue. Electrons that leave a metal, against the brightness of the lamp."""

from _p5_01 import FULL, Frame, base, figure, invented, page, say, says

H = 2.6
BLUE, RED = "#1D4ED8", "#B91C1C"


@figure("p5-01-strong-red-weak-blue", size=(FULL, H), kind="graph",
        alt="The number of electrons that leave a metal in a second against the brightness of the lamp. The blue points lie on a straight line that begins at zero and goes up. The red points stay at zero up to the brightest lamp.")
def draw(c):
    page(c, FULL, H)
    f = Frame(c, (0, 10), (0, 10), (1.0, 1.05, 10.6, 5.6))
    f.axes("", "", xticks=(), yticks=(), over=(0.3, 0.2))
    f.curve(lambda x: 0.9 * x, 0, 10, color=BLUE, width=1.5)
    f.curve(lambda x: 0.0, 0, 10, color=RED, width=2.0, dash="dashed")
    invented(c, [f(x, 0.9 * x) for x in (1, 3, 5, 7, 9)], colour=BLUE)
    invented(c, [f(x, 0) for x in (1, 3, 5, 7, 9)], colour=RED)
    say(c, *(f(10, 9) + (0.2, 0)), "blue light", color=BLUE)
    say(c, *(f(10, 0) + (0.4, 0.35)), "red light: none", color=RED)
    say(c, 1.0, 6.15, "electrons in each second", color="mutedtext")
    say(c, 10.9, 0.55, "brightness of the lamp", pos="left", color="mutedtext")
    say(c, 0.75, 1.05, "0", pos="left", size="footnotesize")
    says(c, 13.4, 6.15, "invented")
