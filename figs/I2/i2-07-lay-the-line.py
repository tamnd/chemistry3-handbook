"""I2, Chapter 7, fig:hmp-lay-the-line. Two pencil lines through calcium, manganese and zinc, and the humps that remain."""

from _i2_07 import (
    EIGHT,
    FIVE,
    HUE,
    METAL,
    bar,
    d,
    frame,
    given,
    hump,
    line,
    page,
    points,
    row_axis,
    say,
)
from chb.figlib import FULL, figure


@figure("i2-07-lay-the-line", size=(FULL, 3.55), aspect="auto", kind="graph",
        alt="Above, the eight points with one line from calcium to manganese and one from manganese to zinc. Below, what is left above the lines: calcium 0, chromium 111, manganese 0, iron 62, cobalt 81, nickel 126, copper 92, zinc 0 kJ/mol.")
def lay_the_line(c):
    page(c, FULL, 3.55)
    g = frame(c, (-0.5, 10.5), (2400, 3080), (1.7, 4.45, 13.2, 8.45))
    g.axes("", "", xticks=(), yticks=(2400, 2600, 2800, 3000), over=0.0, grid=False)
    c.path([g(n, line(n)) for n in (0, 5, 10)], color=METAL, width=1.4)
    for metal in FIVE:
        c.segment(g(d(metal), line(d(metal))), g(d(metal), given(metal)), color=HUE[metal], width=1.6, dash="dashed")
    points(c, g)
    h = frame(c, (-0.5, 10.5), (0, 160), (1.7, 1.25, 13.2, 3.85))
    h.axes("", "", xticks=(), yticks=(0, 50, 100, 150), over=0.0, grid=False)
    row_axis(c, h, 1.25, 0)
    for metal in EIGHT:
        x, y = h(d(metal), hump(metal))
        if metal in FIVE:
            bar(c, x - 0.24, x + 0.24, 1.25, y, HUE[metal], 0.45)
        say(c, x, y + 0.27, f"{hump(metal):.0f}", bold=metal in FIVE)
    say(c, 0.1, 8.75, "heat given out, in kJ/mol", pos="right", hue="muted")
    say(c, 0.1, 4.1, "above the line, in kJ/mol", pos="right", hue="muted")
