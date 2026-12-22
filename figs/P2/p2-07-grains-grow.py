"""P2, Chapter 7, fig:cat-grains-grow. The same mass of metal as many small grains, as nine larger ones, and as one.

The widths are those of aoyama2024 for a new converter layer, one kept at 900 °C and one kept at 1000 °C."""

import math

from chb.figlib import FULL, figure

WIDTH = (26.1, 92.8, 190.7)                            # nm
CO = (9.42, 2.65, 1.29)                                # mL for each gram of palladium
COUNT = [round((WIDTH[2] / w) ** 3) for w in WIDTH]
SURFACE = [n * w ** 2 / WIDTH[2] ** 2 for n, w in zip(COUNT, WIDTH, strict=True)]
assert COUNT == [390, 9, 1] and [round(s, 1) for s in SURFACE] == [7.3, 2.1, 1.0], SURFACE
assert [round(x / CO[2], 1) for x in CO] == [7.3, 2.1, 1.0]


@figure("p2-07-grains-grow", size=(FULL, 2.5), panels=3, kind="particles",
        alt="Three squares with the same amount of metal. Left 390 grains of 26 nanometres, middle 9 grains of 93 nanometres, right one "
            "grain of 191 nanometres.")
def grains_grow(*panels):
    box = 640
    for c, n, w, words in zip(panels, COUNT, WIDTH, ("new", "after 900 °C", "after 1000 °C"), strict=True):
        c.path([(0, 0), (box, 0), (box, box), (0, box)], closed=True, color="muted", width=0.6)
        across = math.ceil(math.sqrt(n))
        down = math.ceil(n / across)
        step = (box / across, box / down)
        for i in range(n):
            j = i // across
            here = across if j < down - 1 else n - across * (down - 1)
            c.circle(((i % across + 0.5 + (across - here) / 2) * step[0], (j + 0.5) * step[1]), w / 2, width=0.5, fill="#5F6B73")
        c.caption = f"{words}: {n} × {w:.0f} nm"
