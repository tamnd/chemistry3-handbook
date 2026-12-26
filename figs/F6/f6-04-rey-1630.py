"""F6, Chapter 4, fig:phg-rey-1630. The tin of Brun: 38 ounces before, 45 ounces after, and the full gain of the formula of today."""

from _f6_04 import FULL, GREY, INK, SOURCE, STRUT, TODAY, box, figure, gain, page, say, tint


FULL_CALX = 38 * (1 + gain("Sn", 1, 2) / 100)                   # ounces, if all the tin becomes SnO2
assert round(FULL_CALX, 1) == 48.2 and round(100 * 7 / 38, 1) == 18.4


@figure("f6-04-rey-1630", size=(FULL, 2.5), aspect="auto", kind="graph",
        alt="Three bars. Tin before: 38 ounces. Calx after: 45 ounces, with the last seven ounces marked. A dashed bar: 48.2 "
            "ounces, the most that is possible, from the formula of today.")
def rey_1630(c):
    page(c, FULL, 2.5)
    at = lambda v: 3.3 + v * 0.183
    for y, name, value, words in ((5.1, "tin, before", 38, "38 ounces"), (3.6, "calx, after", 45, "45 ounces")):
        say(c, 3.05, y, name, pos="left", size="normalsize")
        box(c, at(0), y - 0.42, at(38), y + 0.42, tint(SOURCE, 0.6), SOURCE, 1.0)
        if value > 38:
            box(c, at(38), y - 0.42, at(value), y + 0.42, SOURCE, SOURCE, 1.0)
            c.text(((at(38) + at(value)) / 2, y), STRUT + r"\textbf{+ 7}", color="white", size="footnotesize")
        say(c, at(value) + 0.2, y, words, pos="right", color=SOURCE)
    y = 2.1
    c.polygon([(at(0), y - 0.42), (at(FULL_CALX), y - 0.42), (at(FULL_CALX), y + 0.42), (at(0), y + 0.42)], color=TODAY, fill="white", width=1.3, dash="dashed")
    say(c, 3.05, y, "all of it changed", pos="left", size="normalsize", color=TODAY)
    say(c, at(0) + 0.3, y, "48.2 ounces, by the formula of today", pos="right", color=TODAY)
    c.segment((at(38), 1.45), (at(38), 5.75), color=INK, width=0.9, dash="dotted")
    c.path([(at(0), 1.1), (at(50) + 0.1, 1.1)], color=GREY, width=1.0)
    for v in range(0, 51, 10):
        c.segment((at(v), 1.02), (at(v), 1.18), color=GREY, width=1.0)
        say(c, at(v), 0.7, str(v), color=GREY)
    say(c, 3.05, 0.7, "ounces", pos="left", color=GREY)
    say(c, at(0), 5.95, "1630, page 36 of the book of Rey", pos="right", color=SOURCE)
