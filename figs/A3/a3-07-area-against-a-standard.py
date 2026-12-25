"""A3, Chapter 7, fig:ift-area. A line of a standard beside a line of the sample, with their areas."""

from _a3_07 import ANALYTE, frame, line, model, page, say, under
from chb.figlib import FULL, figure


@figure("a3-07-area-against-a-standard", size=(FULL, 2.6), aspect="auto", kind="spectrum",
        alt="Two lines with fields under them. The line of the standard has the area 1.0 and stands for 2 hydrogen atoms in a molecule. The wider and lower line of the sample has the area 1.2 and stands for 3 hydrogen atoms.")
def area_against_a_standard(c):
    page(c, FULL, 2.6)
    model(c, 13.3, 6.3)
    g = frame(c, (0, 10), (0, 1.1), (0.6, 1.2, 13.0, 5.3))
    for at, w, area, hue, words, more in ((7.0, 0.16, 1.0, "#6B7280", "standard, 10.0 mg", "2 hydrogen atoms"), (2.8, 0.26, 1.2, ANALYTE, "sample, ? mg", "3 hydrogen atoms")):
        tall = 0.16 * area / w
        under(c, g, lambda v, a=at, b=w, h=tall: h / (1 + ((v - a) / b) ** 2), hue, 0.65, n=900, width=1.5)
        x, y = g(at + 0.55, 0)[0], 4.6
        say(c, x, y, words, pos="right", bold=True, hue=hue if hue == ANALYTE else "ink")
        say(c, x, y - 0.5, more, pos="right", small=True)
        say(c, x, y - 1.0, f"area {area:.1f}", pos="right")
    line(c, g, 0, 0, 10, 0, hue="ink", width=1.0)
    say(c, 6.8, 0.65, "chemical shift; in most spectra it runs from right to left", small=True, hue="muted")
