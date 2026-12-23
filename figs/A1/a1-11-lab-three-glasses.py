"""A1, Chapter 11, fig:cal-lab-glasses. One round of the last drop: behind the screen, and after the screen is gone."""

from _a1_11 import STRUT, page

from chb.figlib import FULL, figure

COLOURS = "real"
CLEAR, BLUE = "#F4FAFF", "#B9DBFA"


def cup(c, x, y, fill, w=1.15, h=1.6, level=0.72):
    t = lambda u: w / 2 * (0.82 + 0.18 * u)
    c.polygon([(x - t(0), y), (x + t(0), y), (x + t(level), y + level * h), (x - t(level), y + level * h)], fill=fill, color="#8FA3B5", width=0.6)
    c.path([(x - t(1), y + h), (x - t(0), y), (x + t(0), y), (x + t(1), y + h)], color="#4B5563", width=1.2)


@figure("a1-11-lab-three-glasses", size=(FULL, 2.35), aspect="auto", kind="apparatus",
        alt="Left: a screen hides three cups on white paper; above it a die shows three dots. Right: the screen is gone, and three cups stand on the paper under the words left, middle and right. The cup in the middle is pale "
            "blue, the others are clear. Below: seven or more right of ten rounds.")
def rounds(c):
    page(c, FULL, 2.35)
    y = 1.35
    for x0, words in ((0.2, "1. behind the screen"), (7.0, "2. the reader names one cup")):
        c.text((x0 + 3.1, 5.55), STRUT + words)
        c.polygon([(x0, y - 0.35), (x0 + 6.2, y - 0.35), (x0 + 5.8, y + 0.25), (x0 + 0.4, y + 0.25)], fill="#FFFFFF", color="muted", width=0.9)
    for k in range(3):
        cup(c, 1.6 + 1.75 * k, y, BLUE if k == 1 else CLEAR)
        cup(c, 8.4 + 1.75 * k, y, BLUE if k == 1 else CLEAR)
        c.text((8.4 + 1.75 * k, 3.35), STRUT + ("left", "middle", "right")[k], color="mutedtext")
    c.polygon([(0.75, y - 0.2), (5.95, y - 0.2), (5.95, y + 1.05), (0.75, y + 1.05)], fill="#C9A876", color="#7A5B22", width=1.1)
    c.text((3.35, y + 0.42), STRUT + "the screen", color="ink")
    c.rounded_rect(1.0, 3.75, 2.0, 4.75, 0.14, fill="#FFFFFF", color="#374151", width=1.3)
    for d in (-0.26, 0, 0.26):
        c.circle((1.5 + d, 4.25 + d), 0.085, n=16, fill="#111827", color="#111827")
    c.arrow((2.2, 4.25), (3.25, 3.3), color="muted", width=1.3)
    c.text((2.95, 4.2), STRUT + "3 or 4: the middle", pos="right", color="mutedtext")
    c.text((6.75, 0.35), STRUT + "Ten rounds. Seven or more must be right.")
