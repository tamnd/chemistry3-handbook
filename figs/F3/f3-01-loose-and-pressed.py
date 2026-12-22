"""F3, Chapter 1, fig:val-loose-and-pressed. The same sheets loose and pressed. Drawn, not measured."""

from _f3_01 import MEAN, READ, math

from chb.figlib import WIDE, figure

SHEETS = 12


@figure("f3-01-loose-and-pressed", size=(WIDE, 2.0), kind="drawing",
        alt="Two stacks of twelve sheets seen from the edge. The left one is loose: its sheets are a little wavy, with air between "
            "them. The right one is pressed from above and below and is clearly thinner, with the same number of sheets.")
def loose_and_pressed(c):
    def stack(x, step, wave):
        for k in range(SHEETS):
            y = 0.2 + step * k
            pts = [(x + 0.1 * j, y + wave * math.sin(0.75 * 0.1 * j * (1 + 0.13 * (k % 5)) + 1.7 * k)) for j in range(56)]
            c.path(pts, color=READ, width=2.0)
        return 0.2 + step * (SHEETS - 1)

    top = stack(0, 0.27, 0.075)
    c.text((2.75, 3.75), "loose, with air in between", pos="center")
    low = stack(8.2, 0.155, 0.0)
    c.arrow((10.95, low + 1.15), (10.95, low + 0.2), color=MEAN, width=1.6)
    c.arrow((10.95, -0.75), (10.95, 0.0), color=MEAN, width=1.6)
    c.text((10.95, 3.75), "pressed", pos="center")
    for x, y in ((6.0, top), (14.2, low)):
        c.segment((x - 0.2, 0.1), (x + 0.2, 0.1), width=0.8)
        c.segment((x - 0.2, y + 0.1), (x + 0.2, y + 0.1), width=0.8)
        c.segment((x, 0.1), (x, y + 0.1), width=0.8)
