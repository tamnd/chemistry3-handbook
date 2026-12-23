"""E1, Chapter 5, fig:tea-lab-page. The page for a week of the paper lab, with one invented line."""

from _e1_05 import TEAL, page, quad, say, tint

from chb.figlib import FILL, FULL, figure

COLUMNS = ((0.0, "day"), (1.25, "serving"), (4.0, "hour"), (5.2, "size"), (6.75, "low"), (7.8, "high"), (8.95, "until"), (11.2, "how the"))
FIRST = ("Mon", "filter coffee", "7:30", "200 mL", "64", "139", "about 20 min", "woke once")


@figure("e1-05-lab-caffeine-page", size=(FULL, 3.0), kind="drawing",
        alt="A page with eight columns: day, serving, hour, size, low and high content in milligrams, how long until you slept, and how the night was. The first line is filled in: Monday, "
            "filter coffee, 7:30, 200 mL, 64, 139. Below is a box with the lines of EFSA from May 2015.")
def week(c):
    page(c, FULL, 3.0)
    second = {"low": "mg", "high": "mg", "until": "you slept", "how the": "night was"}
    top, row = 7.35, 0.56
    quad(c, 0, top - 1.0, 13.4, top, fill="#F3F4F6")
    for (x, name), words in zip(COLUMNS, FIRST, strict=True):
        say(c, x + 0.12, top - 0.3, name, pos="right")
        if name in second:
            say(c, x + 0.12, top - 0.7, second[name], pos="right")
        say(c, x + 0.12, top - 1.0 - 0.5 * row, words, "accent", "right")
        c.segment((x, top), (x, top - 1.0 - 7 * row), color="muted", width=0.6)
    c.segment((13.4, top), (13.4, top - 1.0 - 7 * row), color="muted", width=0.6)
    for y in (top, *(top - 1.0 - row * k for k in range(8))):
        c.segment((0, y), (13.4, y), color="muted", width=0.6)
    c.rounded_rect(0, 0.15, 13.4, 2.2, 0.12, color=TEAL, width=0.9, fill=tint(TEAL, 0.93), layer=FILL)
    say(c, 0.25, 1.85, r"\textbf{EFSA, May 2015: no safety concern up to}", pos="right")
    say(c, 0.25, 1.38, "400 mg on one day, for healthy adults who are not pregnant", pos="right")
    say(c, 0.25, 0.94, "200 mg on one day, for women who are pregnant or breast-feed", pos="right")
    say(c, 0.25, 0.5, "3 mg for each kilogram of body weight on one day, for children and teenagers", pos="right")
