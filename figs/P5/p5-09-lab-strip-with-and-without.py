"""P5, Chapter 9, fig:cfl-lab-strip. What the scale of the box should show without a leaf and behind one and two layers."""

import math

from _p5_09 import FULL, WAVES, W, bell, dark, figure, leaf, np, page, say, says, visible

H = 2.5


@figure("p5-09-lab-strip-with-and-without", size=(FULL, H), kind="drawing",
        alt="Three strips over a scale from 60 to 115 mm. The lamp without a leaf shows blue at 69 mm, a weaker place at 74 mm, then green, yellow and red. Behind one layer the blue is weak and a dark place stands at 105 mm in the red. Behind two layers the blue is nearly gone, the dark place is black, and green stays.")
def draw(c):
    page(c, FULL, H)
    x0, x1 = 2.35, W - 0.5
    lamp = bell(452, 22, 0.95) + bell(560, 150, 0.95)
    lamp = lamp / lamp.max()
    mm = lambda nm: 300 * math.tan(math.asin(nm * 500 / 1e6))  # noqa: E731
    nms = lambda v: math.sin(math.atan(v / 300)) * 2000  # noqa: E731
    at = lambda v: x0 + (x1 - x0) * (v - 60) / 55  # noqa: E731
    for k, n in enumerate((0, 1, 2)):
        y = 5.0 - 1.1 * k
        t = lamp * 10 ** -leaf(n)
        m = 150
        for j in range(m):
            a, b = 60 + 55 * j / m, 60 + 55 * (j + 1) / m
            nm = nms((a + b) / 2)
            fill = dark(visible(nm), np.interp(nm, WAVES, t)) if nm <= 700 else "#000000"
            c.polygon([(at(a), y - 0.4), (at(b) + 0.012, y - 0.4), (at(b) + 0.012, y + 0.4), (at(a), y + 0.4)], color=None, width=0, fill=fill)
        say(c, x0 - 0.2, y, ("the lamp", "1 layer", "2 layers")[k], pos="left")
    for v in range(60, 116, 5):
        c.segment((at(v), 2.38), (at(v), 2.25 if v % 10 else 2.18), width=0.8)
        if v % 10 == 0:
            say(c, at(v), 1.93, str(v), pos="center", size="footnotesize")
    c.segment((x0, 2.38), (x1, 2.38), width=0.8)
    for nm in (450, 480, 550, 600, 660, 690):
        c.segment((at(mm(nm)), 5.4), (at(mm(nm)), 5.55), width=0.8)
        say(c, at(mm(nm)), 5.8, str(nm), pos="center", size="footnotesize")
    say(c, x0 - 0.2, 5.8, "nm", pos="left", color="mutedtext")
    say(c, x0, 1.3, "place on the scale in mm, for $L = 300$ mm", color="mutedtext")
    says(c, W - 0.3, 0.45, "computed with a model of the lamp")
