"""O1, Chapter 1, fig:car-one-urea. The same molecule from a kidney and from a factory, and a mixed crowd that no test on a molecule can sort."""

import numpy as np
from _o1_01 import CENTRE, GREY, IN, OUT, STRUT, page, read, sticks

from chb.figlib import FULL, figure, tint

COLOURS = "real"


@figure("o1-01-one-urea", size=(FULL, 2.35), aspect="auto", kind="particles",
        alt="Left, a kidney and a box with six molecules of urea. Right, a factory and a box with six molecules of urea. Between them a larger box holds twelve molecules, all alike, "
            "with the question which came from where.")
def one_urea(c):
    page(c, FULL, 2.35)
    urea = read("urea")
    x, y = 1.75, 5.0
    t = np.linspace(0, 2 * np.pi, 90)
    c.polygon([(x + 0.55 * np.cos(u) - 0.28 * np.exp(-6 * np.sin(u) ** 2) * (np.cos(u) > 0) * np.cos(u), y + 0.72 * np.sin(u)) for u in t], fill="#B4534B", color="ink", width=1.0)
    c.path([(x + 0.2, y), (x + 0.55, y - 0.15), (x + 0.7, y - 0.8)], color="#D9A441", width=2.6)
    x = 11.7
    for k in range(3):
        c.polygon([(x - 0.95 + 0.5 * k, 5.05), (x - 0.95 + 0.5 * k, 5.4), (x - 0.45 + 0.5 * k, 5.05)], fill="#94A3B8", color="ink", width=0.8)
    c.polygon([(x - 0.95, 4.3), (x + 0.95, 4.3), (x + 0.95, 5.05), (x - 0.95, 5.05)], fill="#CBD5E1", color="ink", width=1.0)
    c.polygon([(x + 0.62, 5.05), (x + 0.85, 5.05), (x + 0.82, 5.85), (x + 0.65, 5.85)], fill="#9A3412", color="ink", width=0.8)
    for k in range(4):
        c.polygon([(x - 0.8 + 0.42 * k, 4.55), (x - 0.55 + 0.42 * k, 4.55), (x - 0.55 + 0.42 * k, 4.8), (x - 0.8 + 0.42 * k, 4.8)], fill="#FDE68A", color="ink", width=0.5)
    rng = np.random.default_rng(3)

    def crowd(x0, y0, x1, y1, cols, rows, colour):
        c.rounded_rect(x0, y0, x1, y1, 0.15, fill=tint(colour, 0.93), color=colour, width=1.0)
        dx, dy = (x1 - x0) / cols, (y1 - y0) / rows
        for i in range(cols):
            for j in range(rows):
                p = (x0 + (i + 0.5) * dx + rng.uniform(-0.07, 0.07), y0 + (j + 0.5) * dy + rng.uniform(-0.05, 0.05))
                sticks(c, urea, p, scale=0.17, turn=float(rng.uniform(0, 360)), tilt=float(rng.uniform(-70, 70)))

    crowd(0.15, 1.35, 3.35, 3.75, 3, 2, IN)
    crowd(10.1, 1.35, 13.3, 3.75, 3, 2, OUT)
    crowd(4.6, 1.35, 8.86, 4.7, 4, 3, GREY)
    c.arrow((3.5, 2.55), (4.45, 2.55), width=1.3)
    c.arrow((9.95, 2.55), (9.0, 2.55), width=1.3)
    c.text((1.75, 0.8), STRUT + "from a kidney", color=IN)
    c.text((11.7, 0.8), STRUT + "from a factory", color=OUT)
    c.text((6.73, 0.8), STRUT + "mixed")
    c.text((6.73, 5.25), STRUT + "Which came from where?", color=CENTRE)
