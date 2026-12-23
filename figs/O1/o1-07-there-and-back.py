"""O1, Chapter 7, fig:hil-there-and-back. Iodide takes the place of iodide: one hill of 75 kJ/mol, read from both sides."""

from _o1_07 import HIGH, LOW, frame, level, number, page, way

from chb.figlib import WIDE, figure

HEIGHT = 75.4                                              # kJ/mol, the line of data/O1/hughes-1935.csv


@figure("o1-07-there-and-back", size=(WIDE, 2.3), kind="energy-profile",
        alt="A profile whose two ends have the same height. Iodide and R I at the left, R I and iodide at the right. An arrow of 75 kilojoule per mole goes up from "
            "each side to the same pass.")
def hill(c):
    page(c, WIDE, 2.3)
    y0, y1 = 1.55, 1.55 + 0.047 * HEIGHT
    frame(c, 0.5, 0.75, 10.5, 5.35, "progress", "")
    c.text((0.65, 5.45), "energy", pos="right", gap=0)
    way(c, (1.8, 5.4, 9.0), (y0, y1, y0), half=0.8)
    level(c, 2.6, 8.2, y0)
    level(c, 3.9, 6.9, y1)
    number(c, 4.0, y0, y1, "75", colour=LOW, pos="left", at=0.72)
    number(c, 6.8, y0, y1, "75", colour=HIGH, at=0.72)
    c.text((5.4, y0 + 0.75), "kJ/mol", pos="center")
    c.label((1.8, y0), r"\mathrm{^{*}I^- + R{-}I}", pos="below", gap=4)
    c.label((9.0, y0), r"\mathrm{R{-}{^{*}I} + I^-}", pos="below", gap=4)
