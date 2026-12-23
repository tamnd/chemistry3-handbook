"""E1, Chapter 8, fig:lau-liquid. The five jobs in a usual powder and in a usual liquid."""

from _e1 import page
from _e1_08 import JOBS, STRUT, job

from chb.figlib import FULL, figure

ROWS = (("surfactants, a little soap", "surfactants, more of them, soap"), ("zeolite, washing soda, citrate", "soap, citrate, phosphonates"),
        ("enzymes", "enzymes"), ("percarbonate and its helper", "nothing"), ("brightener in white powder, perfume", "brightener in some, perfume"))
assert len(ROWS) == len(JOBS)


@figure("e1-08-powder-or-liquid", size=(FULL, 2.05), kind="drawing",
        alt="A table of the five jobs. Loosen fat, clear the water, cut, and change the look: powder and liquid both have something for them. Take the colour: the "
            "powder has percarbonate with its helper, the liquid has nothing.")
def two(c):
    page(c, FULL, 2.05)
    xs = (0.25, 3.35, 8.9)
    for x, t in zip(xs, ("job", "a powder", "a liquid"), strict=True):
        c.text((x, 4.85), STRUT + t, pos="right", gap=0, color="mutedtext")
    for y in (5.12, 4.55, 0.12):
        c.segment((0.1, y), (13.35, y), width=0.6)
    for k, (a, b) in enumerate(ROWS):
        y = 4.1 - 0.88 * k
        job(c, (0.45, y), k + 1)
        c.text((0.8, y), STRUT + JOBS[k + 1][0], pos="right", gap=0)
        c.text((xs[1], y), STRUT + a, pos="right", gap=0)
        if b == "nothing":
            c.path([(xs[2] - 0.15, y - 0.36), (13.3, y - 0.36), (13.3, y + 0.36), (xs[2] - 0.15, y + 0.36)], closed=True, color=JOBS[4][1], width=1.0, dash="dashed")
        c.text((xs[2], y), STRUT + b, pos="right", gap=0)
