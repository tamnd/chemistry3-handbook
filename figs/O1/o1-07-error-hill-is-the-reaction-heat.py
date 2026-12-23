"""O1, Chapter 7, fig:hil-error-heat. A hill of 95 kJ/mol, an end 60 below the start, and the three arrows."""

from _o1_07 import GREY, HILL, WARM, frame, level, number, page, way

from chb.figlib import WIDE, figure

START, PASS, END = 0, 95, -60
assert PASS - END == 155


@figure("o1-07-error-hill-is-the-reaction-heat", size=(WIDE, 2.6), kind="energy-profile",
        alt="One hill with three arrows. From the start up to the pass 95, grey. From the end up to the pass 155, grey. From the start down to the end 60, red, with the words: "
            "the heat of the reaction.")
def heat(c):
    page(c, WIDE, 2.6)
    ys = [1.2 + 0.0285 * (e + 60) for e in (START, PASS, END)]
    frame(c, 0.4, 0.7, 10.6, 6.1, "progress", "")
    c.text((0.55, 6.2), "energy", pos="right", gap=0)
    way(c, (1.5, 3.9, 7.4), ys, half=0.8)
    level(c, 2.3, 10.2, ys[0])
    level(c, 3.0, 8.0, ys[1])
    number(c, 3.1, ys[0], ys[1], "95", colour=GREY, pos="left", at=0.7)
    number(c, 7.4, ys[2], ys[1], "155", colour=GREY, at=0.8)
    c.arrow((8.15, ys[0]), (8.15, ys[2]), color=WARM, width=1.6)
    c.text((8.3, ys[0] - 0.55), "60 kJ/mol:", pos="right", gap=0, color=WARM)
    c.text((8.3, ys[0] - 0.97), "the heat", pos="right", gap=0, color=WARM)
    c.text((1.5, ys[0]), "start", pos="below", gap=4, color=HILL)
    c.text((7.6, ys[2]), "end", pos="above", gap=4, color=HILL)
