"""P1, Chapter 9, fig:bon-lab-lamp. The lamp tester of the home lab: its own test, a dry solid, and a solution."""

import numpy as np
from _p1_09 import COPPER, MARK, tint

from chb.figlib import FULL, figure

RED, LEAD = "#C8202B", "#5B6670"


def cell(c, x, y):
    """A 1.5 V cell of length 2.2 that lies with its plus end to the right."""
    c.rounded_rect(x, y - 0.42, x + 2.0, y + 0.42, 0.08, width=0.8, fill="#3F4A54")
    c.polygon([(x + 1.35, y - 0.42), (x + 1.92, y - 0.42), (x + 1.92, y + 0.42), (x + 1.35, y + 0.42)], fill=COPPER, color="none", width=0)
    c.rounded_rect(x + 2.0, y - 0.15, x + 2.2, y + 0.15, 0.03, width=0.8, fill="#C9D0D6")


def led(c, x, y, lit):
    """A red LED that stands on its two legs; the long leg is on the left and gets the plus side."""
    c.segment((x - 0.22, y), (x - 0.22, y - 1.35), color=LEAD, width=1.3)
    c.segment((x + 0.22, y), (x + 0.22, y - 0.95), color=LEAD, width=1.3)
    t = np.linspace(0, np.pi, 24)
    dome = [(x + 0.45, y), *[(x + 0.45 * np.cos(a), y + 0.55 + 0.45 * np.sin(a)) for a in t], (x - 0.45, y)]
    c.polygon(dome, fill=RED if lit else tint(RED, 0.45), color="ink", width=0.9)
    if lit:
        for a in np.radians((10, 50, 90, 130, 170)):
            u = np.array([np.cos(a), np.sin(a)])
            c.segment((x, y + 0.55) + 0.68 * u, (x, y + 0.55) + 1.0 * u, color=RED, width=1.4)


def tester(c, left, right, lit):
    """Two cells in a row, the resistor and the LED, with wires to the two strips, which end at left and right."""
    y = 8.2
    cell(c, 0.6, y)
    cell(c, 2.8, y)
    c.path([(0.6, y), (0.15, y), (0.15, left[1]), left], color="ink", width=1.1)
    c.path([(5.0, y), (5.5, y)], color=RED, width=1.1)
    c.path([(6.9, y), (7.78, y)], color=RED, width=1.1)
    c.rounded_rect(5.5, y - 0.22, 6.9, y + 0.22, 0.12, width=0.8, fill="#E5D3AE")
    led(c, 8.0, y + 1.35, lit)
    c.path([(8.22, y + 0.4), (9.75, y + 0.4), (9.75, right[1]), right], color=RED, width=1.1)
    c.label((0.45, y + 0.3), "-", pos="above", gap=1)
    c.label((5.2, y + 0.3), "+", pos="above", gap=1)


def strip(c, p, q, w=0.3):
    """A copper strip from p to q, seen on its flat side."""
    p, q = np.array(p, float), np.array(q, float)
    u = (q - p) / np.hypot(*(q - p))
    n = 0.5 * w * np.array([-u[1], u[0]])
    c.polygon([p + n, q + n, q - n, p - n], fill=COPPER, color="ink", width=0.7)


@figure("p1-09-lab-lamp", size=(FULL, 2.75), panels=3, kind="apparatus",
        alt="Three drawings of one circuit: two cells in a row, from the plus end a resistor of 100 ohm, then the long leg "
            "of a red LED; from its short leg a wire goes to a copper strip, and another wire goes from the minus end to a "
            "second strip. First: the strips touch each other and the LED is lit. Second: the strips lie apart in "
            "a small heap of dry grains. Third: the strips stand at two opposite walls of an open cup with a solution, far "
            "from each other.")
def lab_lamp(*panels):
    words = ("The test of the tester", "A dry solid", "A solution, for 5 seconds")
    for i, (c, name) in enumerate(zip(panels, words, strict=True)):
        c.caption = name
        c.view(-0.4, 10.2, -0.6, 11.2)
        if i == 2:
            tester(c, (2.6, 4.9), (7.4, 4.9), False)
            c.polygon([(2.4, 0.2), (7.6, 0.2), (7.85, 3.5), (2.15, 3.5)], fill=tint("#7FB7E6", 0.7), color="none", width=0)
            c.path([(2.0, 4.6), (2.4, 0.2), (7.6, 0.2), (8.0, 4.6)], width=1.3)
            strip(c, (2.75, 0.9), (2.4, 5.2))
            strip(c, (7.25, 0.9), (7.6, 5.2))
            c.text((5, 1.9), "Epsom salt", pos="center")
            c.text((5, 1.1), "in water", pos="center")
            continue
        y = 1.0
        c.polygon([(1.2, y - 0.5), (8.6, y - 0.5), (8.6, y - 0.28), (1.2, y - 0.28)], fill="#2F3A44", color="none", width=0)
        if i == 0:
            tester(c, (1.9, 2.4), (8.0, 2.4), True)
            strip(c, (2.0, 2.45), (5.6, 0.95))
            strip(c, (7.9, 2.45), (4.4, 0.95))
            c.text((2.6, 7.6), "two cells", pos="below", gap=2)
            c.text((6.2, 7.9), "100 Ω", pos="below", gap=2)
            c.text((7.3, 10.75), "red LED", pos="left", gap=2)
            c.text((7.6, 9.75), "long leg", pos="left", gap=2)
            c.text((5.0, 2.6), "strips touch", pos="above", gap=0, color=MARK)
        else:
            tester(c, (1.9, 2.4), (8.0, 2.4), False)
            rng = np.random.default_rng(9)
            for row, half in ((0, 1.5), (1, 1.05), (2, 0.55)):
                for x in np.arange(-half, half + 0.01, 0.34):
                    p, a = np.array([4.95 + x, y - 0.1 + 0.29 * row]), rng.uniform(0, np.pi / 2)
                    c.polygon([p + 0.2 * np.array([np.cos(a + k * np.pi / 2), np.sin(a + k * np.pi / 2)]) for k in range(4)], fill="white", color="ink", width=0.6)
            strip(c, (2.0, 2.45), (4.35, 1.05))
            strip(c, (7.9, 2.45), (5.55, 1.05))
            c.text((5.0, 2.6), "strips apart", pos="above", gap=0, color=MARK)
