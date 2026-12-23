"""S13, Chapter 12, fig:dec-inside-your-body. A person with 44 marks, each for 100 decays of potassium-40 in one second."""

import math

from _s13 import page
from _s13_12 import ALPHA, HALF, person, tint

from chb.figlib import FULL, figure

RATE = 140 / 39.0983 * 6.02214076e23 * 1.17e-4 * math.log(2) / HALF["K-40"]      # 0.0117 percent of potassium is potassium-40
assert 4350 < RATE < 4480


@figure("s13-12-inside-your-body", size=(FULL, 2.7), kind="drawing",
        alt="A person from the front with 44 small stars spread over the whole body. Beside it: 70 kilograms of body, 140 grams of "
            "potassium, about 4400 decays in each second. One star stands for 100 decays in one second.")
def body(c):
    page(c, FULL, 2.7)
    for x, y in person(c, 3.0, 0.35, 6.2, fill=tint("#CA8A04", 0.85), inside=(44, 3)):
        star(c, x, y)
    for y, big, words in ((5.4, "70 kg", "a whole body"), (3.9, "140 g", "potassium in it"), (2.4, "4400", "decays in each second")):
        c.text((8.1, y), big, pos="left", size="large")
        c.text((8.5, y), words, pos="right")
    for y in (5.4, 3.9):
        c.arrow((7.45, y - 0.4), (7.45, y - 1.1), color="ink", width=0.9)
    star(c, 7.45, 1.1, 0.13)
    c.text((8.5, 1.1), "100 decays in one second", pos="right", size="footnotesize")


def star(c, x, y, r=0.085):
    pts = [(x + (r if k % 2 == 0 else 0.42 * r) * math.cos(math.pi * k / 5 + math.pi / 2), y + (r if k % 2 == 0 else 0.42 * r) * math.sin(math.pi * k / 5 + math.pi / 2)) for k in range(10)]
    c.path(pts, closed=True, color=ALPHA, fill=ALPHA, width=0.3)
