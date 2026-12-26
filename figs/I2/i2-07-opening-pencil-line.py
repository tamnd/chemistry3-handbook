"""I2, Chapter 7, fig:hmp-opening. Graph paper with the heats of eight ions and a pencil line through three of them."""

from _i2_07 import EIGHT, ROW, frame, line, page, pencil, points, say
from chb.figlib import FULL, figure


@figure("i2-07-opening-pencil-line", size=(FULL, 3.3), aspect="auto", kind="drawing",
        alt="A sheet of graph paper with eight points above the metals calcium, chromium, manganese, iron, cobalt, nickel, copper and zinc. A pencil has drawn two lines, from calcium to manganese and on to zinc. The points between them lie above the "
            "lines and make two humps.")
def opening_pencil_line(c):
    page(c, FULL, 3.3)
    c.polygon([(0.15, 0.1), (13.3, 0.1), (13.3, 8.25), (0.15, 8.25)], fill="#F8FAFC", color="light", width=1.0)
    for k in range(65):
        x = 0.35 + 0.2 * k
        c.segment((x, 0.1), (x, 8.25), color="#D8EAF3", width=0.9 if k % 5 == 0 else 0.35)
    for k in range(41):
        y = 0.2 + 0.2 * k
        c.segment((0.15, y), (13.3, y), color="#D8EAF3", width=0.9 if k % 5 == 0 else 0.35)
    g = frame(c, (0, 10), (2400, 3080), (1.75, 1.6, 11.75, 7.6))
    c.path([g(0, line(0)), g(5, line(5)), g(10, line(10))], color="#475569", width=1.6)
    points(c, g, r=0.15)
    for n, metal in enumerate(ROW):
        if metal in EIGHT:
            say(c, g(n, 0)[0], 1.05, metal, bold=True)
    say(c, 0.6, 7.75, "heat given out", pos="right", hue="muted")
    c.arrow((0.85, 5.9), (0.85, 7.4), color="muted", width=1.0)
    pencil(c, g(10, line(10)), -76, long=3.0, w=0.2)
    say(c, 6.6, 0.5, "smaller ions, from left to right", hue="muted")
    c.arrow((9.2, 0.5), (10.2, 0.5), color="muted", width=1.0)
