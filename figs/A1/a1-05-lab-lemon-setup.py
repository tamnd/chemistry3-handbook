"""A1, Chapter 5, fig:abt-lab-setup. The two solutions, the small cup on the scale, and the row of six cups on a tray."""

from _a1_05 import GREY, INK, STRUT, cabbage, page

from chb.figlib import FULL, figure

COLOURS = "real"


def cup(c, x, y, w, h, colour, full, name=""):
    """An open cup, a little wider at its rim, with the middle of its floor at (x, y)."""
    def side(z):
        return w / 2 * (0.8 + 0.2 * z / h)
    z = full * h
    c.polygon([(x - side(0), y), (x + side(0), y), (x + side(z), y + z), (x - side(z), y + z)], fill=colour, color=None)
    c.path([(x - side(h), y + h), (x - side(0), y), (x + side(0), y), (x + side(h), y + h)], color="#5B6472", width=1.2)
    if name:
        c.rounded_rect(x - 0.24, y + 0.12 * h, x + 0.24, y + 0.12 * h + 0.46, 0.05, fill="white", color="#9AA3AF", width=0.6)
        c.text((x, y + 0.12 * h + 0.23), STRUT + name, gap=0)


@figure("a1-05-lab-lemon-setup", size=(FULL, 2.6), aspect="auto", kind="drawing",
        alt="Left two cups with clear liquid and the labels A and W. In the middle a small open cup with a spoon on a scale. Right, on a tray before white paper, six cups with numbers: cup 1 is violet, "
            "the other five are red.")
def setup(c):
    page(c, FULL, 2.6)
    c.segment((0.1, 0.95), (13.36, 0.95), color="#8A8F98", width=2.0)
    for x, name in ((0.85, "A"), (2.25, "W")):
        cup(c, x, 1.0, 1.15, 1.75, "#DCE6EE", 0.62, name)
    c.text((1.55, 0.45), STRUT + "the solutions")
    c.rounded_rect(3.55, 1.0, 5.75, 1.55, 0.1, fill="#EEF1F4", color="#5B6472", width=1.0)
    c.rounded_rect(4.1, 1.1, 5.2, 1.45, 0.04, fill="white", color="#5B6472", width=0.6)
    c.segment((3.7, 1.65), (5.6, 1.65), color="#5B6472", width=2.2)
    c.segment((4.75, 1.95), (5.45, 3.75), color=GREY, width=2.6)
    cup(c, 4.65, 1.7, 1.15, 1.25, "#DCE6EE", 0.6)
    c.text((4.65, 0.45), STRUT + "W, on the scale")
    c.polygon([(6.4, 1.25), (13.25, 1.25), (13.25, 5.6), (6.4, 5.6)], fill="white", color="#C3C9D1", width=0.9)
    c.text((9.82, 5.2), STRUT + "white paper", color="mutedtext")
    c.path([(6.25, 1.2), (6.35, 1.0), (13.25, 1.0), (13.36, 1.2)], color=INK, width=1.6)
    for k in range(6):
        cup(c, 7.05 + 1.11 * k, 1.05, 1.0, 1.7, cabbage(6.75) if k == 0 else cabbage(2.4), 0.68, str(k + 1))
    c.arrow((7.05, 4.1), (7.05, 3.0), width=1.1)
    c.text((6.6, 4.4), STRUT + "the colour of the end", pos="right", gap=0)
    c.text((9.82, 0.45), STRUT + "six cups on a tray")
