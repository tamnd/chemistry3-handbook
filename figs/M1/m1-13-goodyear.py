"""M1, Chapter 13, fig:hrd-goodyear. A rubber coat before and after 1839."""

import math

from _m1_13 import ONE, TWO, hook, lines, page, panel

from chb.figlib import FULL, figure


def coat(c, x, y, wavy=0.0, colour="#D9B98A"):
    """A coat with the middle of its lower edge at (x, y)."""
    pts = [(-0.9, 0), (-0.65, 1.6), (-1.35, 0.95), (-1.6, 1.25), (-0.75, 2.45), (-0.3, 2.65), (0.3, 2.65), (0.75, 2.45), (1.6, 1.25), (1.35, 0.95), (0.65, 1.6), (0.9, 0)]
    low = [(0.9 - 1.8 * k / 12, (-wavy if k % 2 else 0)) for k in range(1, 12)] if wavy else []
    c.polygon([(x + a, y + b) for a, b in pts + low], fill=colour, color="#7C4A12", width=1.3)
    c.segment((x, y - (wavy if wavy else 0)), (x, y + 2.6), color="#7C4A12", width=0.9)
    for k in range(3):
        c.circle((x + 0.16, y + 0.6 + 0.65 * k), 0.05, fill="#7C4A12", color="#7C4A12", width=0.5)


def sun(c, x, y, r=0.3):
    c.circle((x, y), r, fill="#FCD34D", color=TWO, width=1.0)
    for k in range(8):
        u, v = math.cos(math.pi * k / 4), math.sin(math.pi * k / 4)
        c.segment((x + 1.35 * r * u, y + 1.35 * r * v), (x + 1.85 * r * u, y + 1.85 * r * v), color=TWO, width=1.2)


def flake(c, x, y, r=0.42):
    for k in range(3):
        u, v = math.cos(math.pi * k / 3 + math.pi / 6), math.sin(math.pi * k / 3 + math.pi / 6)
        c.segment((x - r * u, y - r * v), (x + r * u, y + r * v), color=ONE, width=1.4)


@figure("m1-13-goodyear", size=(FULL, 2.5), kind="story",
        alt="Three pictures of a coat. In summer, beside a sun, the lower edge of the first coat hangs down in drops. In winter, beside a snowflake, the second coat stands stiff by itself with its sleeves out. The "
            "third coat, beside a sun and a snowflake, keeps its shape and has a tick mark.")
def story(c):
    page(c, FULL, 2.5)
    for k, t in enumerate((["summer:", "soft and sticky"], ["winter:", "stiff"], ["with ties of sulfur:", "the same in both"])):
        x = 0.1 + 4.55 * k
        panel(c, x, 1.3, x + 4.25, 6.2, k=0.97)
        lines(c, x + 2.12, 0.65, t)
    coat(c, 2.0, 2.1, wavy=0.35)
    sun(c, 3.7, 5.5)
    c.segment((4.95, 1.75), (8.6, 1.75), color="muted", width=1.0)
    c.polygon([(5.9, 1.75), (5.95, 3.5), (5.05, 3.55), (5.05, 3.95), (6.1, 4.1), (6.5, 4.3), (7.1, 4.3), (7.5, 4.1), (8.55, 3.95), (8.55, 3.55), (7.65, 3.5), (7.7, 1.75)], fill="#C9CEDA", color="#475569", width=1.6)
    c.segment((6.8, 1.75), (6.8, 4.25), color="#475569", width=0.9)
    flake(c, 8.2, 5.5)
    coat(c, 11.1, 1.9)
    sun(c, 10.0, 5.5)
    flake(c, 11.2, 5.5)
    hook(c, 12.7, 5.45, r=0.28)
