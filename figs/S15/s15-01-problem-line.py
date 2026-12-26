"""S15, Chapter 1, fig:gra-problem-line. An empty line of lengths."""

from _s15 import STRUT, page, powers

from chb.figlib import FULL, figure


@figure("s15-01-problem-line", size=(FULL, 1.15), kind="graph",
        alt="A line of lengths in metres with marks from ten to the minus six to ten to the four, and room above it to write. Under four marks stand the words one micrometre, one millimetre, one metre and one kilometre.")
def line(c):
    page(c, FULL, 1.15)
    x_of = powers(c, 0.9, 12.4, 1.45, -6, 4)
    for v, words in ((1e-6, "1 µm"), (1e-3, "1 mm"), (1, "1 m"), (1e3, "1 km")):
        c.text((x_of(v), 0.45), STRUT + words, size="footnotesize", color="mutedtext")
