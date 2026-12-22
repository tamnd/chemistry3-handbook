"""F4, Chapter 1, fig:nam-sapa. Grape juice is boiled down to a third in a pan of lead, as Pliny tells it."""

from _f4_names import COUNT, MINUS, STRUT, page, tint

from chb.figlib import FULL, figure

JUICE = "#7A2E5D"


def pan(c, x, y, w, h, level, strong=0.45):
    r = w / 2
    c.polygon([(x - r, y), (x + r, y), (x + r + 0.12 * level * h, y + level * h), (x - r - 0.12 * level * h, y + level * h)], fill=tint(JUICE, 1 - strong), color=None)
    c.path([(x - r - 0.12 * h, y + h), (x - r, y), (x + r, y), (x + r + 0.12 * h, y + h)], width=2.6, color="muted")


def flame(c, x, y):
    c.curve([(x, y + 0.62), (x - 0.13, y + 0.34), (x - 0.2, y + 0.14), (x - 0.1, y), (x + 0.1, y), (x + 0.2, y + 0.14), (x + 0.13, y + 0.34)], closed=True,
            fill=tint(COUNT, 0.35), color=COUNT, width=0.8)


@figure("f4-01-sapa-story", size=(FULL, 2.1), aspect="auto", kind="story",
        alt="Three pictures. One: three measures of grape juice go into a pan of lead over a fire. Two: one measure is left, thick "
            "and sweet, and lead ions from the wall of the pan are in it. Three: the syrup goes into the wine, and nobody at the "
            "table can see the lead.")
def sapa_story(c):
    page(c, FULL, 2.1)
    for k, words in enumerate(("three parts of juice", "boiled down to one", "into the wine")):
        x = 0.1 + 4.48 * k
        c.rounded_rect(x, 0.85, x + 4.28, 5.2, 0.12, color="muted", width=0.8, fill="white")
        c.text((x + 2.14, 0.42), STRUT + f"{k + 1}. {words}")
    pan(c, 2.24, 1.9, 2.6, 1.8, 0.9, 0.35)
    pan(c, 6.72, 1.9, 2.6, 1.8, 0.3, 0.8)
    for x in (1.4, 2.24, 3.08, 5.88, 6.72, 7.56):
        flame(c, x, 1.02)
    c.text((2.24, 4.6), STRUT + "a pan of lead", color="mutedtext")
    c.text((6.72, 4.6), STRUT + "thick and sweet", color="mutedtext")
    for x in (5.95, 6.72, 7.49):
        c.circle((x, 2.17), 0.24, fill="white", color=MINUS, width=0.9)
        c.label((x, 2.17), r"\mathrm{Pb}", pos="center", size="tiny")
    for x in (10.2, 12.2):
        c.polygon([(x - 0.55, 3.9), (x + 0.55, 3.9), (x + 0.32, 2.6), (x - 0.32, 2.6)], fill=tint(JUICE, 0.5), width=1.0)
        c.path([(x, 2.6), (x, 1.75)], width=1.2)
        c.path([(x - 0.45, 1.75), (x + 0.45, 1.75)], width=1.2)
    c.text((11.2, 4.6), STRUT + "nobody sees the lead", color=MINUS)
