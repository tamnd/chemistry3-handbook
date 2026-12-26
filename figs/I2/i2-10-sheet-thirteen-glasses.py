"""I2, Chapter 10, fig:stb-sheet. The empty sheet for the thirteen glasses, with the four heights of Step 4."""
from _i2 import STRUT, page
from _i2_10 import GLASSES, Frame

from chb.figlib import FULL, figure

H = 3.3


@figure("i2-10-sheet-thirteen-glasses", size=(FULL, H), aspect="auto", kind="graph",
        alt="An empty grid. The lower axis goes from minus 5 to minus 1, the left axis from 0 to 4. Four dashed lines lie at 0.5, 1.5, 2.5 and 3.5.")
def sheet(c):
    import math
    page(c, FULL, H)
    f = Frame(c, 1.5, 1.0, 13.0, 7.5, (-5, -1), (0, 4.2))
    assert all(-5 < math.log10(g[2]) < -1 and 0 < g[3] < 4.2 for g in GLASSES)
    for k in range(41):
        x = f.x(-5 + 0.1 * k)
        c.segment((x, f.low), (x, f.high), color="light", width=0.9 if k % 5 == 0 else 0.35)
    for k in range(43):
        y = f.y(0.1 * k)
        c.segment((f.left, y), (f.right, y), color="light", width=0.9 if k % 5 == 0 else 0.35)
    f.axes([-5, -4, -3, -2, -1], [0, 1, 2, 3, 4], grid=False)
    c.label((13.0, 0.27), r"\log[\mathrm{NH_3}]", pos="left", gap=0)
    c.label((1.5, 7.85), r"\bar n", pos="right", gap=0)
    for v in (0.5, 1.5, 2.5, 3.5):
        c.segment(f.at(-5, v), f.at(-1, v), color="#B45309", width=1.2, dash="dashed")
        c.label((1.32, f.y(v)), f"{v}", pos="left", gap=0, color="#B45309", size="footnotesize", tick=True)
    c.text((13.0, 7.85), STRUT + "ammonia on copper", pos="left", gap=0, color="mutedtext")
