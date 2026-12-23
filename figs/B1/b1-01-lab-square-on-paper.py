"""B1, Chapter 1, fig:cel-lab-square. The sheet of the lab at one part in 3.3: the square of 20 cm, its 35 circles of 17 mm and the
circle of 84 mm beside it."""

from _b1 import STRUT, page
from _b1_01 import ACROSS, RIBOSOME, SIDE, ball, bar, frame, ribosome, scatter

from chb.figlib import FULL, figure

W, H = 0.95 * FULL, 2.8
S = 6.0 / SIDE                                        # cm for 1 nm of the cell, which is 4 mm on the table
TABLE = 4.0                                           # mm on the table for 1 nm
assert round(ACROSS * TABLE) == 17 and round(RIBOSOME * TABLE) == 84 and SIDE * TABLE == 200


@figure("b1-01-lab-square-on-paper", size=(W, H), kind="drawing",
        alt="A square sheet, 20 cm wide, with 35 circles of 17 mm that lie without touching. Between them are gaps of all sizes, and none is as large as the circle of 84 mm that lies beside the sheet.")
def f(c):
    page(c, W, H)
    x, y = 0.1, 1.0
    frame(c, x, y, 6.0, 6.0, fill="#FFFFFF", width=1.2)
    for a, b in scatter(35, SIDE, SIDE, ACROSS, 4, inside=True, gap=0.15):
        ball(c, x + S * a, y + S * b, ACROSS / 2 * S)
    c.arrow((x, 0.72), (x + 6.0, 0.72), both=True)
    c.text((x + 3.0, 0.35), STRUT + "20 cm, for 50 nm in the cell")
    r = RIBOSOME / 2 * S
    u = 6.9 + r
    ribosome(c, u, 5.6, S)
    c.text((u + r + 0.2, 5.8), STRUT + "ribosome", pos="right", gap=0)
    c.text((u + r + 0.2, 5.35), STRUT + "84 mm", pos="right", gap=0)
    ball(c, u, 3.4, ACROSS / 2 * S)
    c.text((u + r + 0.2, 3.6), STRUT + "protein", pos="right", gap=0)
    c.text((u + r + 0.2, 3.15), STRUT + "17 mm, 35 times", pos="right", gap=0)
    bar(c, 6.9, 1.4, 50 / TABLE * S, "5 cm on the table")
