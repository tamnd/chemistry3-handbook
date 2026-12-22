"""F3, Preface, fig:f3-one-number. One number from a kitchen in the middle, and the thirteen chapters as questions around it.

The number is the density of Section 5.1: five fills of a syringe, 50 mL, a simulated display of 50.7 g (_f3_05.py)."""

from _f3_05 import DENSITY, DISPLAY, MEAN, READ, SPREAD, VOLUME, WATER

from chb.figlib import FULL, figure, tint

assert (f"{DENSITY:.3f}", f"{WATER[20]:.3f}", DISPLAY, VOLUME) == ("1.015", "0.998", 50.7, 50.0)
LEFT = ["What exactly was measured?", "Is the unit the right one?", "Would I get it again?", "Is it off each time?", "What do I not know?",
        "How do the doubts add up?"]
RIGHT = ["How many digits may I write?", "Is it different from 0.998?", "Do more points say the same?", "What if one reading looks odd?",
         "Would others find the same?", "Is my water like yours?"]
LAST = "Who made the number in the table?"
COLOURS = [READ] * 4 + [SPREAD] * 3 + [MEAN] * 4 + ["#8A5A00"] * 2         # the four parts of the volume
DY = 0.62


@figure("f3-00-one-number-many-doubts", size=(FULL, 2.7), aspect="auto", kind="map",
        alt="In the middle a box with the number 1.015 grams per millilitre, and below it: water from a kitchen. Around it stand thirteen numbered "
            "questions, one for each chapter. Left, 1 to 6: " + " ".join(LEFT) + " Right, 7 to 12: " + " ".join(RIGHT) + " Below, 13: " + LAST)
def doubts(c):
    c.rounded_rect(-1.7, -0.62, 1.7, 0.62, 0.15, fill=tint(MEAN, 0.9), color=MEAN, width=1.2)
    c.label((0, 0.2), r"\mathbf{1.015}\ \mathrm{g/mL}", pos="center")
    c.text((0, -0.28), "water from a kitchen", size="small")
    for side, words, first in ((-1, LEFT, 1), (1, RIGHT, 7)):
        for i, w in enumerate(words):
            y = (2.5 - i) * DY
            colour = COLOURS[first + i - 1]
            x = side * 2.5
            c.segment((side * 1.76, 0.44 * (2.5 - i) / 2.5), (x - side * 0.2, y), color="light", width=0.8)
            c.point((x, y), color=colour, r=6.2)
            c.text((x, y), str(first + i), size="footnotesize", color="white", pos="center")
            c.text((x + side * 0.3, y), w, pos="right" if side > 0 else "left", size="small", gap=0)
    y = -2.15
    c.segment((0, -0.68), (0, y + 0.2), color="light", width=0.8)
    c.point((0, y), color=COLOURS[12], r=6.2)
    c.text((0, y), "13", size="footnotesize", color="white", pos="center")
    c.text((0.3, y), LAST, pos="right", size="small", gap=0)
    c.view(-6.4, 6.4, -2.45, 1.8)
