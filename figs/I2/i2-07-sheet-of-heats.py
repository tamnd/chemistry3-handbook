"""I2, Chapter 7, fig:hmp-sheet. Eight points on graph paper without a line."""

from _i2_07 import EIGHT, d, frame, given, page, row_axis, say
from chb.figlib import FULL, figure


@figure("i2-07-sheet-of-heats", size=(FULL, 3.6), aspect="auto", kind="graph",
        alt="Graph paper with the heats of calcium, chromium, manganese, iron, cobalt, nickel, copper and zinc as points, from 2400 to 3050 kJ/mol, one small square for 10. No line is drawn.")
def sheet_of_heats(c):
    page(c, FULL, 3.6)
    g = frame(c, (-0.5, 10.5), (2400, 3060), (1.6, 1.3, 13.2, 8.4))
    for k in range(67):
        c.segment(g(-0.5, 2400 + 10 * k), g(10.5, 2400 + 10 * k), color="#D8EAF3", width=1.0 if k % 10 == 0 else 0.35)
    for k in range(56):
        x = -0.5 + 0.2 * k
        c.segment(g(x, 2400), g(x, 3060), color="#D8EAF3", width=0.35)
    g.axes("", "", xticks=(), yticks=(2400, 2500, 2600, 2700, 2800, 2900, 3000), over=0.0, grid=False)
    row_axis(c, g, 1.3, 2400)
    for metal in EIGHT:
        x, y = g(d(metal), given(metal))
        c.segment((x - 0.13, y), (x + 0.13, y), width=1.3)
        c.segment((x, y - 0.13), (x, y + 0.13), width=1.3)
    say(c, 0.1, 8.8, "heat given out, in kJ/mol; one small step is 10", pos="right", hue="muted")
    say(c, 0.1, 0.5, "d electrons", pos="right", hue="muted", small=True)
