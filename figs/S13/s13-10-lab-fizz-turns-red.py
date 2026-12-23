"""S13, Chapter 10, fig:tre-lab-fizz-turns-red. The three cups of the home lab, the jar with the juice and the syringe, on one scale."""

from _s13_10 import JUICE

from chb.figlib import BACK, FULL, figure, tint

COLOURS = "real"
GREY = "#6B7280"


def vessel(c, x, y, low, high, tall, level, colour, thin=0.0):
    """An open glass on the floor y with the half widths low and high in cm, filled up to the height level."""
    r = low + (high - low) * level / tall
    c.path([(x - low, y), (x + low, y), (x + r, y + level), (x - r, y + level)], closed=True, color=None, fill=tint(colour, thin))
    c.path([(x - high, y + tall), (x - low, y), (x + low, y), (x + high, y + tall)], color="ink", width=1.0)


@figure("s13-10-lab-fizz-turns-red", size=(FULL, 2.1), kind="apparatus",
        alt="On a table stand a jar with purple cabbage juice, a syringe with 5 mL of juice, and three open cups with the signs W, F and S. The cup W with water is blue. "
            "The cup F with sparkling water is pink to violet and has small bubbles. The cup S with washing soda is yellow-green. Each cup has a red mark: not for drinking.")
def cups(c):
    c.view(0, 53.0, 0, 53.0 * 2.1 / 5.3)
    y = 4.6
    c.segment((0.3, y), (52.7, y), color="muted", width=0.9, layer=BACK)
    vessel(c, 4.6, y, 3.2, 3.2, 9.0, 6.4, "#6F4A94", 0.0)
    c.text((4.6, y - 1.2), "juice", pos="center")
    c.path([(10.6, y), (17.0, y), (17.0, y + 1.5), (10.6, y + 1.5)], closed=True, color="ink", width=0.9, fill="white")
    c.path([(10.6, y), (13.8, y), (13.8, y + 1.5), (10.6, y + 1.5)], closed=True, color=None, fill="#6F4A94")
    c.path([(10.6, y), (17.0, y), (17.0, y + 1.5), (10.6, y + 1.5)], closed=True, color="ink", width=0.9)
    c.segment((13.8, y + 0.75), (18.9, y + 0.75), color="muted", width=1.6)
    c.segment((18.9, y), (18.9, y + 1.5), color="ink", width=1.4)
    c.segment((9.3, y + 0.75), (10.6, y + 0.75), color="ink", width=2.0)
    c.text((14.0, y - 1.2), "5 mL for each cup", pos="center")
    for x, name, colour, words in ((25.6, "W", JUICE[7], "still water"), (36.2, "F", "#A8488F", "sparkling water"), (46.8, "S", JUICE[11], "with washing soda")):
        vessel(c, x, y, 2.6, 3.4, 9.6, 6.2, colour, 0.12)
        c.text((x, y + 11.2), name, pos="center", size="large")
        c.text((x, y - 1.2), words, pos="center")
        c.circle((x, y + 3.4), 1.05, color="#BE123C", width=1.4, fill="white")
        c.path([(x - 0.42, y + 3.95), (x - 0.28, y + 2.8), (x + 0.28, y + 2.8), (x + 0.42, y + 3.95)], color="ink", width=0.8)
        c.segment((x - 0.74, y + 2.66), (x + 0.74, y + 4.14), color="#BE123C", width=1.4)
    for dx, dy in ((-1.9, 1.2), (-1.7, 4.6), (1.7, 1.6), (2.0, 4.9), (-0.5, 5.4), (1.0, 0.9), (-0.9, 0.8)):
        c.circle((36.2 + dx, y + dy), 0.17, color="white", width=0.8)
    c.text((36.2, 1.4), "Nobody drinks from these cups.", pos="center", color="mutedtext")
