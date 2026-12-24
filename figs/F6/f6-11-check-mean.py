"""F6, Chapter 11, fig:irb-check-mean. The mean atomic weight against the part of radium atoms: a straight line."""

from _f6_11 import FULL, GREY, Graph, INK, SLIP, figure, page, say


@figure("f6-11-check-mean", size=(FULL, 2.6), aspect="auto", kind="graph",
        alt="A graph with the part of radium atoms from 0 to 100 percent on the lower axis and the mean atomic weight on the side. A straight line goes from 137 at 0 percent to 225 at 100 percent. An orange dashed line marks the mean 181 and meets the line, and an orange question mark stands on the lower axis below that place.")
def check(c):
    page(c, FULL, 2.6)
    g = Graph(c, (1.1, 1.25, 13.0, 6.0), (0, 100), (130, 230))
    g.frame((137, 181, 225), (0, 20, 40, 60, 80, 100))
    g.line([(0, 137), (100, 225)], color=INK, width=1.8)
    c.path([g.at(0, 181), g.at(50, 181), g.at(50, 130)], color=SLIP, width=1.3, dash="dashed")
    say(c, g.x(50), 0.92, r"\textbf{?}", color=SLIP)
    say(c, 0.4, 6.3, "mean atomic weight of the metal", pos="right", color=GREY)
    say(c, 7.05, 0.35, "part of the metal atoms that is radium, in percent", color=GREY)
