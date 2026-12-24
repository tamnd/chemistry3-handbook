"""I2, Chapter 3, fig:cis-shapes-table. The empty page for the results of the lab."""

from _i2_03 import page

from chb.figlib import FULL, figure
from chb.figlib import table as tb

WIDTHS = [2.0, 1.9, 2.1, 2.9, 2.1, 2.0]


@figure("i2-03-three-shapes-result", size=(FULL, 3.3), aspect="auto", kind="drawing",
        alt="A page with empty boxes. A table has the rows hexagon, prism and octahedron and the columns two marks, three marks, more or less than found, ways to "
            "join, and different mirror image. Below stand the beginnings of two sentences, once for before and once for after the hands.")
def three_shapes_result(c):
    page(c, FULL, 3.29)
    tb.Table(c, [[name, "", "", "", "", ""] for name in ("hexagon", "prism", "octahedron")],
                 head=["shape", "two marks", "three marks", "more than found?", "blades: ways", "other image"], height=0.95, widths=WIDTHS,
                 at=(0.12, 8.18))
    right = 13.1
    for k in range(1, 6):
        x = 0.12 + sum(WIDTHS[:k])
        c.segment((x, 8.2 - 4 * 0.95), (x, 8.18), color="light", width=0.8)
    for k, words in enumerate(("before I read about the hands", "after I read about the hands")):
        y = 3.75 - 1.95 * k
        c.text((0.25, y), r"\strut " + words, pos="right", gap=0, color="mutedtext")
        c.text((0.25, y - 0.62), r"\strut The octahedron is", pos="right", gap=0)
        c.segment((3.35, y - 0.78), (10.2, y - 0.78), color="mutedtext", width=0.9)
        c.segment((10.6, y - 0.78), (11.5, y - 0.78), color="mutedtext", width=0.9)
        c.text((11.6, y - 0.62), r"\strut percent", pos="right", gap=0)
        c.text((0.25, y - 1.24), r"\strut It could still be that", pos="right", gap=0)
        c.segment((3.7, y - 1.4), (right, y - 1.4), color="mutedtext", width=0.9)
