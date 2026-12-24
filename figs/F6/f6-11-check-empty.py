"""F6, Chapter 11, fig:irb-check-empty. The L rule of 1914 from place 68 to place 78, and the line of a sample."""

from _f6_11 import FULL, GREY, Graph, INK, SLIP, figure, l_line, page, say


@figure("f6-11-check-empty", size=(FULL, 2.7), aspect="auto", kind="graph",
        alt="A graph with the place from 68 to 78 on the lower axis and the wavelength of the L line in angstrom on the side, from 1.2 to 1.8. A curve falls from about 1.79 at 68 to about 1.32 at 78. An orange dashed line marks the sample at 1.570, goes to the curve and then down to an orange question mark.")
def check(c):
    page(c, FULL, 2.7)
    g = Graph(c, (1.1, 1.3, 13.0, 6.3), (67.5, 78.5), (1.25, 1.85))
    g.frame(((1.3, "1.3"), (1.4, "1.4"), (1.5, "1.5"), (1.6, "1.6"), (1.7, "1.7"), (1.8, "1.8")), (68, 70, 74, 76, 78))
    g.line([(67.6 + 0.1 * k, l_line(67.6 + 0.1 * k)) for k in range(109)], color=INK, width=1.8)
    n = 7.4 + 81.0 / 1.570**0.5
    c.path([g.at(67.5, 1.570), g.at(n, 1.570), g.at(n, 1.25)], color=SLIP, width=1.3, dash="dashed")
    say(c, g.x(67.65), g.y(1.57) - 0.28, "the sample: 1.570", pos="right", color=SLIP)
    say(c, g.x(n), 0.97, r"\textbf{?}", color=SLIP)
    say(c, g.x(73.9), g.y(1.6), "the L rule of 1914", pos="right")
    say(c, 0.4, 6.6, r"wavelength of the L line in \AA", pos="right", color=GREY)
    say(c, 7.05, 0.35, "place N", color=GREY)
