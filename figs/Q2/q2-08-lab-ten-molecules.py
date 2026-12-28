"""Q2, Chapter 8, fig:sur-lab-ten. An empty graph for the errors of ten molecules."""
from _q2_08 import FULL, INK, figure, frame, lines, np, page


@figure("q2-08-lab-ten-molecules", size=(FULL, 3.2), kind="graph",
        alt="An empty graph with a grid. Across, the measured Gibbs energy of hydration from −45 to 10 kJ/mol. Up, the error from −12 to 12 kJ/mol. A grey band lies between −2.5 and 2.5.")
def chart(c):
    page(c, FULL, 3.2)
    f = frame(c, (-45, 10), (-12, 12), (1.5, 1.2, 13.0, 7.3))
    c.polygon([f(-45, -2.5), f(10, -2.5), f(10, 2.5), f(-45, 2.5)], color=None, fill="#E5E7EB")
    f.axes("", "", xticks=range(-40, 11, 10), yticks=range(-12, 13, 4), grid=True, over=0)
    c.segment(f(-45, 0), f(10, 0), color=INK, width=1.0)
    lines(c, 7.25, 0.4, "measured, kJ/mol")
    lines(c, 0.3, 7.8, "computed minus measured, kJ/mol", pos="right", size="footnotesize", color="muted")
