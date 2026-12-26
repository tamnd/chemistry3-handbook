"""I2, Chapter 7, fig:hmp-check-hump. The points from manganese to zinc on a fine grid, with the pencil line, to read three distances."""

from _i2_07 import EIGHT, METAL, ROW, frame, line, page, points, say
from chb.figlib import FULL, figure


@figure("i2-07-check-read-the-hump", size=(FULL, 2.9), aspect="auto", kind="graph",
        alt="A closer look at the right half: manganese, iron, cobalt, nickel, copper and zinc on a grid with lines each 20 kJ/mol, from 2700 to 3020, and a pencil line from manganese to zinc. No distance is written.")
def check_read_the_hump(c):
    page(c, FULL, 2.9)
    g = frame(c, (4.7, 10.3), (2700, 3020), (1.7, 1.1, 13.2, 6.75))
    for k in range(17):
        c.segment(g(4.7, 2700 + 20 * k), g(10.3, 2700 + 20 * k), color="light", width=1.0 if k % 5 == 0 else 0.5)
    g.axes("", "", xticks=(), yticks=(2700, 2800, 2900, 3000), over=0.0, grid=False)
    for n in range(5, 11):
        x = g(n, 2700)[0]
        c.segment((x, 1.1), (x, 6.75), color="light", width=0.5)
        say(c, x, 0.7, ROW[n])
        say(c, x, 0.28, str(n), small=True, hue="muted")
    c.path([g(5, line(5)), g(10, line(10))], color=METAL, width=1.4)
    points(c, g, metals=EIGHT[2:], r=0.13)
    say(c, 0.1, 7.1, "heat given out, in kJ/mol; one step of the grid is 20", pos="right", hue="muted")
