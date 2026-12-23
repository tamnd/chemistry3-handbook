"""A2, Chapter 8, fig:cpl-septet-hidden. The three lines of a list, and the seven lines of the curve in the same record."""

from _a2_08 import AXIS, FULL, GREY, PROTON, STRUT, figure, measured, page, row, sheet

LEFT, RIGHT, LISTED = 2.876, 2.757, (2.8301, 2.8163, 2.8025)
HIGH = {2.8301: 0.75, 2.8163: 1.0, 2.8025: 0.79}


@figure("a2-08-septet-hidden", size=(FULL, 3.55), aspect="auto", kind="spectrum",
        alt="Two drawings with the same axis from 2.87 to 2.76 ppm. Above stand three lines. Below is a measured curve with seven lines, and three of them are the "
            "ones above. Under the seven lines are the numbers 1, 6, 15, 20, 15, 6 and 1.")
def hidden(c):
    page(c, FULL, 3.55)
    top = sheet(c, (0.4, 9.6, 6.5, 8.7), LEFT, RIGHT, axis="")
    low = sheet(c, (0.4, 9.6, 1.75, 5.75), LEFT, RIGHT, (2.87, 2.85, 2.83, 2.81, 2.79, 2.77), axis="")
    for v, h in HIGH.items():
        top.bar(v, 0.9 * h, PROTON, 2.4)
        c.segment((top.x(v), 6.4), (low.x(v), low.y(0.9 * h) + 0.1), color=GREY, width=0.7, dash="dotted")
    measured(c, low, 1154)
    for k, v in enumerate(row(6)):
        x = low.x(2.8166 + (3 - k) * 6.88 / 500)
        c.text((x, 0.88), STRUT + str(v), color=PROTON)
    c.text((5.0, 0.2), STRUT + AXIS)
    for y, words in ((7.9, ("the list:", "three lines")), (4.3, ("the curve:", "seven lines"))):
        for k, w in enumerate(words):
            c.text((10.1, y - 0.45 * k), STRUT + w, pos="right", gap=0, color=GREY if k == 0 else "ink")
    c.text((10.1, 1.1), STRUT + "the row for", pos="right", gap=0, color=PROTON)
    c.text((10.1, 0.65), STRUT + "six neighbours", pos="right", gap=0, color=PROTON)
