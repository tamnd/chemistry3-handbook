"""O1, Chapter 7, fig:hil-profile-with-names. The hill of cyclohexane from the chair to the twist with all its words."""

from _o1_07 import HIGH, HILL, LOW, frame, level, number, page, way

from chb.figlib import FULL, figure

START, PASS, END = 0, 43, 21                               # kJ/mol, Chapter 5
assert PASS - END == 22


@figure("o1-07-profile-with-names", size=(FULL, 3.0), kind="energy-profile",
        alt="A profile from a valley at 0 over a pass at 43 to a valley at 21 kilojoule per mole. Three arrows: the height from the start, 43 up, the drop or rise from "
            "start to end, 21 up, and the height from the end, 22 up.")
def names(c):
    page(c, FULL, 3.0)
    k, y0 = 0.105, 1.45
    ys = [y0 + k * e for e in (START, PASS, END)]
    frame(c, 0.6, 0.75, 13.1, 6.85, "progress of the reaction", "")
    c.text((0.75, 6.95), "energy", pos="right", gap=0)
    way(c, (2.0, 6.0, 10.2), ys, half=0.8)
    level(c, 2.8, 12.4, ys[0])
    level(c, 5.0, 10.9, ys[1])
    number(c, 5.1, ys[0], ys[1], ["height", "43 kJ/mol"], colour=HILL, at=0.27)
    number(c, 12.2, ys[0], ys[2], ["rise", "21"], colour=HIGH, pos="left")
    number(c, 10.2, ys[2], ys[1], ["height from", "the end, 22"], colour=LOW, at=0.55)
    level(c, 11.0, 12.4, ys[2])
    c.text((2.0, ys[0]), "valley: the chair", pos="below", gap=4)
    c.text((6.0, ys[1]), "pass (transition state)", pos="above", gap=4)
    c.text((9.7, ys[2]), "valley: the twist", pos="below", gap=4)
