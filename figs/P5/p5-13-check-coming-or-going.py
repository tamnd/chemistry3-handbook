"""P5, Chapter 13, fig:sky-check-clouds. The first line of carbon monoxide of three clouds."""

from _p5_13 import COOL, FULL, Frame, figure, math, page, say, says

H = 2.6


@figure("p5-13-check-coming-or-going", size=(FULL, H), kind="spectrum",
        alt="Three lines one above the other, with one thin upright line through all of them. A stands to the right of it by one and a half lengths of the mark. B stands on it and is wide. C stands to the left of it by two lengths of the mark, which is 20 megahertz long.")
def draw(c):
    page(c, FULL, H)
    for name, y, at, wide in (("A", 4.3, 30, 5), ("B", 2.75, 0, 22), ("C", 1.2, -40, 5)):
        f = Frame(c, (-100, 100), (0, 1), (1.3, y, 12.8, y + 1.15))
        c.segment(f(-100, 0), f(100, 0), color="muted", width=0.7)
        c.path([f(-100 + k, math.exp(-0.5 * ((k - 100 - at) / wide) ** 2)) for k in range(201)], color=COOL, width=1.6)
        say(c, 0.6, y + 0.35, name)
    c.segment((7.05, 1.05), (7.05, 5.75), color="ink", width=0.7)
    say(c, 7.05, 6.05, "115.271 GHz", pos="center", size="footnotesize")
    d = 11.5 * 20 / 200
    c.segment((1.3, 0.6), (1.3 + d, 0.6), width=2.0)
    say(c, 1.45 + d, 0.6, "20 MHz", size="footnotesize")
    c.arrow((9.6, 6.05), (12.8, 6.05), color="mutedtext", width=0.8)
    say(c, 9.45, 6.05, "higher", pos="left", size="footnotesize", color="mutedtext")
    says(c, 13.2, 0.45, "invented")
