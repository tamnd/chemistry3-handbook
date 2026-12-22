"""F3, Chapter 7, fig:rep-lab-scales. The three kinds of weighing of the home lab with tea bags."""

from _f3_07 import RANGE, READ, tint
from _f3_07_lab import ALL, BAGS, FIVE

from chb.figlib import FULL, figure


def scale(c, x, display, w=6.4):
    """A flat scale with a sheet of paper on the pan; gives back the height of the sheet."""
    c.polygon([(x - w / 2, 0), (x + w / 2, 0), (x + w / 2 - 0.3, 1.5), (x - w / 2 + 0.3, 1.5)], fill=tint("muted", 0.8), color="ink", width=1.0)
    c.polygon([(x - 1.75, 0.28), (x + 1.75, 0.28), (x + 1.75, 1.22), (x - 1.75, 1.22)], fill="white", color="ink", width=0.6)
    c.text((x, 0.75), display, pos="center")
    c.segment((x - w / 2 + 0.1, 1.75), (x + w / 2 - 0.1, 1.75), width=2.0)
    c.segment((x - w / 2 + 0.5, 1.98), (x + w / 2 - 0.5, 1.98), color=READ, width=1.6)
    return 2.1


def bag(c, x, y, full=True, h=1.0):
    """A tea bag that stands, seen from the front; with tea, or empty."""
    c.polygon([(x - 0.42, y), (x + 0.42, y), (x + 0.42, y + 0.78 * h), (x + 0.2, y + h), (x - 0.2, y + h), (x - 0.42, y + 0.78 * h)],
              fill="white", color="ink", width=0.8)
    if full:
        c.polygon([(x - 0.33, y + 0.08), (x + 0.33, y + 0.08), (x + 0.33, y + 0.48 * h), (x - 0.33, y + 0.48 * h)], fill=tint(RANGE, 0.35),
                  color=tint(RANGE, 0.35), width=0.3)


@figure("f3-07-lab-scales", size=(FULL, 1.9), kind="apparatus",
        alt="Three flat scales, each with a sheet of paper on the pan. On the first lies one tea bag and the display is 2.41 grams. On the "
            "second stand twenty bags in two rows, 47.26 grams. On the third are five empty bags without tea, 1.54 grams.")
def lab_scales(c):
    for i, (value, words) in enumerate(((BAGS[0], "one bag, 20 times"), (ALL, "all 20 together"), (FIVE, "five empty bags"))):
        x = 7.6 * i
        top = scale(c, x, f"{value:.2f} g")
        if i == 0:
            bag(c, x, top)
        elif i == 1:
            for row in (1, 0):
                for k in range(10):
                    bag(c, x - 2.2 + 0.46 * k + 0.2 * row, top + 0.62 * row)
        else:
            for k in range(5):
                bag(c, x - 2.0 + 1.0 * k, top, full=False)
        c.text((x, -0.7), words, pos="center")
    c.text((-3.0, 3.75), "clean paper", pos="right", gap=0, color=READ)
    c.segment((-2.3, 3.4), (-2.3, 2.1), color=READ, width=0.7)
