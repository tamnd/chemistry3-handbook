"""Q2, Chapter 4, fig:min-check-two-slopes. Two places on a line with the slope at each. The numbers are invented: -12 at 1.0 and +4 at 3.0."""
from _q2_04 import BAD, FULL, HYBRID, STRUT, figure, frame, lines, page


@figure("q2-04-check-two-slopes-one-bend", size=(FULL, 1.75), kind="graph",
        alt="A line with the numbers 0 to 4. At the place 1.0 a short steep piece goes down to the right, with the words slope minus 12. At the place 3.0 a short flatter piece goes up to the right, with the words slope plus 4.")
def chart(c):
    page(c, FULL, 1.75)
    f = frame(c, (0, 4.2), (0, 20), (1.6, 1.0, 11.9, 4.2))
    f.axes("", "", xticks=(0, 1, 2, 3, 4), yticks=(), over=0.2)
    lines(c, 6.7, 0.35, "place")
    for x, g, y, words, color in ((1, -12, 11, "slope −12", BAD), (3, 4, 4.0, "slope +4", HYBRID)):
        d = 0.32 if g < 0 else 0.42
        c.segment(f(x - d, y - g * d), f(x + d, y + g * d), color=color, width=2.4)
        c.segment((f(x, 0)[0], 1.0), f(x, y), color="muted", width=0.8, dash="dashed")
        c.point(f(x, y), color="ink", r=2.4)
        c.text(f(x, y) + (0.5, 0.45), STRUT + words, pos="right", gap=0, color=color)
