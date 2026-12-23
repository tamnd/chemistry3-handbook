"""A1, Chapter 2, fig:sep-lab-setup. The sand in the paper over a cup, and the three plates A, B and W that dry for some days."""

from _a1_02 import STRUT, W, brine, cup, funnel, go, lines, page

from chb.figlib import FULL, figure

H = 2.45


@figure("a1-02-lab-salt-back-setup", size=(FULL, H), aspect="auto", kind="apparatus",
        alt="Left: a funnel with a paper full of wet sand stands over a cup with salt water. An arrow leads to three wide, flat plates with a rim, marked A, B and W, under a sheet of paper like a roof. "
            "A gets the water of one wash, B the water of three washes, W only tap water.")
def setup(c):
    page(c, FULL, H)
    c.segment((0.3, 1.45), (W - 0.3, 1.45), color="muted", width=1.2)
    funnel(c, 1.9, 3.35, h=2.1, half=1.4, sand=0.7, film=0.8, seed=5, r=0.11)
    cup(c, 1.9, 1.48, w=2.2, h=1.55, level=0.55, colour=brine(0.8))
    c.text((2.8, 4.15), STRUT + "wet sand", pos="right", color="mutedtext")
    go(c, (3.35, 2.1), (4.45, 2.1))
    lines(c, 1.9, 0.75, ("one cup, weighed", "each time"), color="mutedtext")
    s = 2.95
    for k, (name, colour, rows) in enumerate((("A", brine(0.75), ("one wash", "with 60 mL")), ("B", brine(0.75), ("three washes", "with 20 mL")), ("W", "#EFF6FD", ("60 mL of", "tap water only")))):
        x = 6.1 + s * k
        c.polygon([(x - 1.12, 1.5), (x + 1.12, 1.5), (x + 1.25, 1.85), (x - 1.25, 1.85)], fill=colour, color=None)
        c.path([(x - 1.38, 2.2), (x - 1.12, 1.5), (x + 1.12, 1.5), (x + 1.38, 2.2)], color="#4B5563", width=1.5)
        c.text((x, 2.55), STRUT + f"\\textbf{{{name}}}")
        lines(c, x, 0.75, rows, color="mutedtext")
        for u in (-0.5, 0.5):
            go(c, (x + u, 2.95), (x + u, 3.7), color="#7AA5D8", width=1.0)
    c.segment((4.75, 4.05), (9.05, 4.55), color="#A8A29E", width=2.4)
    c.segment((9.05, 4.55), (13.3, 4.05), color="#A8A29E", width=2.4)
    c.text((9.05, 5.0), STRUT + "a sheet of paper like a roof; the air takes the water, for some days", color="mutedtext")
