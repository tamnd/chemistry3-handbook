"""F6, Chapter 14, fig:wim-ball. The name of Alice Ball on a line of years, above when it is said and below when it is left out."""

from _f6_14 import FULL, GREY, INK, SLIP, SOURCE, bold, box, dot, figure, page, say

SAID = ((1916, 4.55, "1916", "she works on the oil", "right"), (1922, 3.8, "1922", "Hollmann names her in print", "right"), (1974, 3.8, "1970s", "", "right"), (2000, 4.55, "2000", "plaque", "left"),
        (2026, 4.55, "2026", "landmark", "left"))


@figure("f6-14-ball-four-doors", size=(FULL, 2.0), aspect="auto", kind="story",
        alt="A line of years from 1910 to 2030. Above it, where the name is said: 1916 her work, 1922 Hollmann, the 1970s Ali and Takara, 2000 a plaque, 2026 a landmark. Below it, where it is left out: the papers of Dean from 1920 to 1922, and a long empty stretch from 1922 to the 1970s with no source found.")
def ball(c):
    page(c, FULL, 2.0)
    at = lambda y: 0.7 + (y - 1910) * 12.2 / 120
    c.segment((at(1910), 2.45), (at(2030), 2.45), color=INK, width=1.5)
    for y in range(1920, 2021, 20):
        c.segment((at(y), 2.38), (at(y), 2.52), color=INK, width=1.0)
        say(c, at(y), 2.12, str(y), color=GREY)
    for y, h, year, words, side in SAID:
        c.segment((at(y), 2.45), (at(y), h - 0.05), color=SOURCE, width=0.9)
        dot(c, at(y), 2.45)
        s = 1 if side == "right" else -1
        say(c, at(y) + 0.1 * s, h, (bold(year) + " " + words).strip(), pos=side)
    say(c, at(1974) + 0.1, 3.38, "Ali and Takara", pos="right")
    say(c, 0.1, 3.1, "said", pos="right", color=SOURCE)
    say(c, 0.1, 1.5, "left out", pos="right", color=SLIP)
    box(c, at(1920), 1.3, at(1922) + 0.05, 1.7, SLIP, SLIP, 0.8, r=0.03)
    c.segment((at(1921), 1.3), (at(1921), 0.75), color=SLIP, width=0.9)
    say(c, at(1921) - 0.1, 0.5, bold("1920 to 1922") + " the papers of Dean", pos="right", color=SLIP)
    box(c, at(1923), 1.3, at(1970), 1.7, GREY, "white", 1.0, "dashed")
    say(c, (at(1923) + at(1970)) / 2, 1.5, "no source found that speaks of her", color=GREY)
