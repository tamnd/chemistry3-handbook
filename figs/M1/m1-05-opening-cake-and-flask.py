"""M1, Chapter 5, fig:flr-opening-cake-and-flask. The ages of a town, which nobody can foretell, and the lengths in a flask, which follow a law."""

import math
import random

from _m1_05 import GREY, ONE, TWO, coil, graph, num, page, tint, words

from chb.figlib import FULL, MARK, figure


@figure("m1-05-opening-cake-and-flask", size=(FULL, 3.2), kind="drawing",
        alt="Left: a birthday cake with candles, and below it a bar chart of the ages in a town. The bars go up and down without a rule, and the bar at 37 years has a question mark. "
            "Right: a flask with many chains, and below it the chart of the lengths of the chains. The bars fall in a smooth curve, and the bar at 37 units has the number 3.7 times ten to the 17.")
def opening(c):
    page(c, FULL, 3.2)
    # the cake
    c.rounded_rect(1.7, 5.75, 4.9, 6.75, 0.12, fill=tint(TWO, 0.75), color=TWO, width=1.1)
    c.rounded_rect(1.7, 6.45, 4.9, 6.85, 0.12, fill="white", color=TWO, width=1.1)
    c.segment((1.4, 5.72), (5.2, 5.72), color="ink", width=1.4)
    for k in range(9):
        x = 1.95 + 0.34 * k
        c.segment((x, 6.85), (x, 7.25), color=ONE, width=1.6)
        c.circle((x, 7.39), 0.07, fill="#F59E0B", color=None, layer=MARK)
    # the town: invented numbers
    dice = random.Random(7)
    ages = [max(120, 1400 - (12 * abs(a - 35) if a > 35 else 0) - (430 if 21 <= a <= 25 else 0) + (320 if 44 <= a <= 49 else 0) + dice.uniform(-170, 170)) for a in range(20, 61)]
    f = graph(c, (20, 60), (0, 2000), (1.2, 1.2, 6.0, 4.3), range(20, 61, 10), [], "age, years", "people in the town", grid=False)
    for a, n in zip(range(20, 61), ages, strict=True):
        x0, x1 = f(a - 0.38, 0)[0], f(a + 0.38, 0)[0]
        c.polygon([(x0, 1.2), (x1, 1.2), (x1, f(a, n)[1]), (x0, f(a, n)[1])], fill=TWO if a == 37 else tint(GREY, 0.6), color=None)
    words(c, f(37, 0)[0], f(0, ages[17])[1] + 0.28, "37?", colour=TWO)
    # the flask
    c.polygon([(9.55, 7.55), (9.55, 6.95), (8.45, 5.72), (11.35, 5.72), (10.25, 6.95), (10.25, 7.55)], fill="white", color="ink", width=1.3)
    dice = random.Random(3)
    for k, n in enumerate((14, 30, 22, 9, 40, 18, 12, 25)):
        c.path(coil(n, (8.85 + 0.03 * k, 5.82, 10.95 - 0.03 * k, 6.25), dice), color=ONE if k % 2 else TWO, width=1.0)
    g = graph(c, (20, 60), (0, 1e-2), (8.0, 1.2, 12.8, 4.3), range(20, 61, 10), [], "length, units", "chains in the flask", grid=False)
    for x in range(20, 61):
        y = num(0.99, x)
        x0, x1 = g(x - 0.38, 0)[0], g(x + 0.38, 0)[0]
        c.polygon([(x0, 1.2), (x1, 1.2), (x1, g(x, y)[1]), (x0, g(x, y)[1])], fill=ONE if x == 37 else tint(GREY, 0.6), color=None)
    chains = num(0.99, 37) * 6.022e23 / (113.16 / 0.01)
    assert round(chains / 1e17, 1) == 3.7 and math.sqrt(chains) / chains < 2e-9
    words(c, g(37, 0)[0] + 0.4, g(0, num(0.99, 37))[1] + 0.42, r"37: $3.7\times10^{17}$", colour=ONE)
