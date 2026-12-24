"""B1, Chapter 11, fig:lip-error. A brick wall keeps its hole, and a sheet of lipids closes the gap."""

from _b1 import cross, hook, page
from _b1_11 import EDGE, GREY, SEA, TAIL, arrow, heading, say, sheet, tint
from chb.figlib import FULL, figure
from chb.figlib.tikz import FILL

H = 3.35
BRICK = "#9A3412"


@figure("b1-11-error-wall", size=(FULL, H), kind="drawing",
        alt="Two rows with two pictures each. Upper row, marked wrong: a brick wall with a hole, and later the same wall with the same hole. Lower row, marked right: a sheet of lipids with a gap and red marks at its edges, with arrows that point into the gap, and a moment later the same sheet closed.")
def f(c):
    page(c, FULL, H)
    heading(c, 4.05, 8.15, "a piece is out")
    heading(c, 10.35, 8.15, "a moment later")
    for x0 in (1.25, 7.55):
        for row in range(6):
            y = 5.0 + 0.44 * row
            x = x0 - (0.45 if row % 2 else 0)
            while x < x0 + 5.6 - 0.01:
                a, b = max(x, x0), min(x + 0.9, x0 + 5.6)
                hole = row in (2, 3) and a < x0 + 3.2 and b > x0 + 2.4
                if not hole and b - a > 0.05:
                    c.polygon([(a + 0.02, y), (b - 0.02, y), (b - 0.02, y + 0.4), (a + 0.02, y + 0.4)], color=BRICK, width=0.7, fill=tint(BRICK, 0.62))
                x += 0.9
        c.polygon([(x0, 0.95), (x0 + 5.6, 0.95), (x0 + 5.6, 4.4), (x0, 4.4)], color=None, fill=SEA, layer=FILL)
    y = 2.68
    for a, b in ((1.25, 3.4), (4.7, 6.85), (7.55, 13.15)):
        c.polygon([(a, y - 0.95), (b, y - 0.95), (b, y + 0.95), (a, y + 0.95)], color=None, fill=tint(TAIL, 0.88))
    sheet(c, 1.45, 3.22, y, half=0.95, step=0.42, r=0.17, seed=2)
    sheet(c, 4.88, 6.65, y, half=0.95, step=0.42, r=0.17, seed=3)
    for x, s in ((3.47, 1), (4.63, -1)):
        c.segment((x, y - 0.7), (x, y + 0.7), color=EDGE, width=2.6)
        arrow(c, (x + 0.08 * s, y), (x + 0.5 * s, y), EDGE, 1.4)
    sheet(c, 7.75, 12.95, y, half=0.95, step=0.52, r=0.17, seed=4)
    cross(c, 0.6, 6.3, 0.24)
    hook(c, 0.6, 2.7, 0.26)
    say(c, 10.35, 0.5, "the hole has closed", GREY)
    say(c, 4.05, 0.5, "red: tails that touch water", EDGE)
