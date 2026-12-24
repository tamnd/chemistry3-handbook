"""S15, Chapter 5, fig:pct-rust-grid. Rust: one Fe for one and a half O is not possible, two Fe for three O is."""

import math

from _s15 import MARK, page
from _s15_05 import WALL, ball, words

from chb.figlib import FULL, elements, figure

HALF = [(-math.sin(math.radians(a)), math.cos(math.radians(a))) for a in range(10, 180, 10)]
assert round(30.1 / WALL["O"] / (69.9 / WALL["Fe"]), 2) == 1.50


@figure("s15-05-rust-grid", size=(FULL, 1.75), kind="particles",
        alt="Left: one Fe ball with one and a half O balls, and the words 1 to 1.5, no half atoms. An arrow with times 2. Right: three lines, each with two Fe balls and three O balls, and the words 2 to 3, six Fe and nine O.")
def f(c):
    page(c, FULL, 1.75)
    r = 0.36
    ball(c, 1.3, 2.35, "Fe", r=r)
    ball(c, 2.6, 2.35, "O", r=r)
    red = "#" + elements.element("O").fill
    c.arc((3.5, 2.35), r, 90, 270, color="ink", width=0.8)
    c.path([(3.5, 2.35 + r), (3.5, 2.35 - r)], width=0.8)
    c.region([(3.5, 2.35 + r), *[(3.5 + r * u, 2.35 + r * v) for u, v in HALF], (3.5, 2.35 - r)], color=red, k=0.0)
    c.arc((3.5, 2.35), r, -90, 90, color="muted", width=0.7, dash="dashed")
    words(c, 2.4, 0.85, ["1 to 1.5", "There are no half atoms."])
    c.arrow((5.1, 2.35), (6.9, 2.35), color=MARK, width=1.2)
    c.label((6.0, 2.45), r"\times\,2", pos="above", color=MARK)
    for k in range(3):
        y = 1.55 + 0.82 * k
        for x, s in ((8.2, "Fe"), (9.0, "Fe"), (10.4, "O"), (11.2, "O"), (12.0, "O")):
            ball(c, x, y, s, r=r)
    words(c, 10.1, 0.85 - 0.3, "2 to 3 in each line")
