"""E1, Chapter 6, fig:pan-lab-iron. Iron in tomato soup, measured, and the straight line that the authors foretold: Shi and others, 2024, Table 4."""

from _e1 import page
from _e1_06 import CHAIN, IRON, RUST, quad, tint

from chb.figlib import FILL, FULL, figure
from chb.figlib import physics as ph

SOUP = ((10, 1.28), (20, 2.19), (30, 3.07), (40, 3.78), (50, 4.46), (60, 5.23))
RATE = 0.106                               # mg in a kilogram and minute, from the foretold values 1.06, 2.12 ... 6.37
STEPS = [round(b - a, 2) for a, b in zip([0] + [v for _, v in SOUP], [v for _, v in SOUP])]
assert STEPS == [1.28, 0.91, 0.88, 0.71, 0.68, 0.77]
assert [round(RATE * t, 1) for t, _ in SOUP] == [1.1, 2.1, 3.2, 4.2, 5.3, 6.4]


@figure("e1-06-lab-iron-line", size=(FULL, 2.4), kind="graph",
        alt="Left a graph of the iron in tomato soup against the time. A straight dashed line, the foretold one, rises to 6.4 milligrams in a kilogram after an hour. The six measured points begin "
            "a little above it and end below it, at 5.2. Right six bars for what each ten minutes added: 1.28, 0.91, 0.88, 0.71, 0.68 and 0.77 milligrams.")
def line(c):
    page(c, FULL, 2.4)
    p = ph.Frame(c, (0, 60), (0, 7), box=(0.8, 1.2, 6.0, 4.8))
    p.axes("", "", "", "", xticks=[0, 10, 20, 30, 40, 50, 60], yticks=[0, 1, 2, 3, 4, 5, 6, 7])
    p.curve(([0, 60], [0, 60 * RATE]), color="mutedtext", dash="dashed")
    for t, v in SOUP:
        c.circle(p(t, v), 0.09, fill=CHAIN, color=CHAIN, width=0.4)
    c.text((p(38, 0)[0], p(0, 5.7)[1]), "foretold", color="mutedtext", pos="center")
    c.text((p(52, 0)[0], p(0, 3.35)[1]), "measured", color=CHAIN, pos="center")
    c.text((0.8, 5.3), "iron, mg in 1 kg of soup", pos="right", gap=0)
    c.text((3.4, 0.35), "time, minutes", pos="center")
    b = ph.Frame(c, (0, 60), (0, 1.4), box=(7.7, 1.2, 13.0, 4.8))
    b.axes("", "", "", "", xticks=[0, 10, 20, 30, 40, 50, 60], yticks=[0, 0.5, 1.0])
    for k, v in enumerate(STEPS):
        (x0, y0), (x1, y1) = b(10 * k + 1.5, 0), b(10 * k + 8.5, v)
        quad(c, x0, y0, x1, y1, color=RUST, width=0.8, fill=tint(IRON, 0.5), layer=FILL)
        c.text(((x0 + x1) / 2, y1 + 0.2), f"{v:.2f}", pos="center")
    c.text((7.7, 5.3), "added in each ten minutes, mg", pos="right", gap=0)
    c.text((10.35, 0.35), "time, minutes", pos="center")
