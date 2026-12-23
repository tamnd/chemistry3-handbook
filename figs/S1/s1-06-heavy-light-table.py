"""S1, Chapter 6, fig:flo-heavy-light-table. Four boxes: heavy or light, floats or sinks."""

from _s1 import Art, box, page
from _s1_06 import floats, lie, tub

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("s1-06-heavy-light-table", size=(FULL, 3.5), kind="drawing",
        alt="A table with four boxes. The columns are floats and sinks, and the rows are heavy and light. Heavy and floats: a huge pumpkin at the top of the water. Heavy and sinks: a large stone on the bottom. Light and floats: an apple at the top of the water. Light and sinks: a small metal spoon on the bottom.")
def heavy_light_table(c):
    page(c, FULL, 3.5)
    a = Art(c)
    for k, word in enumerate(("floats", "sinks")):
        a.word((5.0 + 5.62 * k, 8.4), word)
    for k, word in enumerate(("heavy", "light")):
        a.word((1.05, 6.0 - 3.95 * k), word)
    for i in range(2):
        for j in range(2):
            x, y = 2.25 + 5.62 * i, 4.05 - 3.95 * j
            a.shape(box(x, y, x + 5.5, y + 3.85, 0.2), "#FFF6E3", "#C9B99C", 1.2)
            x += 2.75
            with tub(c, x, y + 0.25, 2.35, 3.1, 0.68) as (top, low):
                if i == 0:
                    floats(c, ("pumpkin", "apple")[j], x, top, (1.0, 0.62)[j])
                elif j == 0:
                    lie(c, "stone", (x, low + 0.04), 1.15)
                else:
                    lie(c, "metal spoon", (x, low + 0.04), 0.45)
