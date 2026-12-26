"""A3, Chapter 11: voltage divider."""

from _a3_11 import (
    ANALYTE,
    DISTURB,
    GLASS,
    GREY,
    INK,
    RIGHT,
    lines,
    page,
    resistor,
    screen,
    tint,
    words,
)
from chb.figlib import FULL, figure


@figure("a3-11-voltage-divider", size=(FULL, 2.7), aspect="auto", kind="drawing",
        alt="A circle of wire. On the left the voltage E that the ions make at the glass. At the top the resistance of the glass "
            "with a hundred million ohms. On the right the resistance of the meter, with a box that reads the voltage over it. An "
            "arrow shows one current that goes around.")
def voltage_divider(c):
    page(c, FULL, 2.7)
    c.path([(2.4, 3.9), (2.4, 5.6), (4.6, 5.6)], color=INK, width=1.3)
    c.path([(6.6, 5.6), (8.8, 5.6), (8.8, 4.4)], color=INK, width=1.3)
    c.path([(8.8, 2.4), (8.8, 1.1), (2.4, 1.1), (2.4, 2.8)], color=INK, width=1.3)
    c.circle((2.4, 3.35), 0.55, fill=tint(ANALYTE, 0.8), color=ANALYTE, width=1.6)
    words(c, 2.4, 3.35, "$E$", ANALYTE)
    lines(c, 1.65, 3.75, ["voltage", "that the", "ions make"], pos="left")
    c.rounded_rect(4.6, 5.3, 6.6, 5.9, 0.05, color=GLASS, width=1.6, fill=tint(GLASS, 0.75))
    words(c, 5.6, 6.25, "glass, $R_\\mathrm{g}$: takes a share", GLASS)
    resistor(c, 8.8, 2.4, 4.4, RIGHT, 0.6)
    words(c, 8.35, 3.4, "meter, $R_\\mathrm{m}$", RIGHT, "left")
    c.path([(8.8, 4.9), (11.4, 4.9), (11.4, 4.0)], color=GREY, width=0.9)
    c.path([(8.8, 1.9), (11.4, 1.9), (11.4, 2.8)], color=GREY, width=0.9)
    screen(c, 11.4, 3.4, "$E_\\mathrm{read}$", 2.2, 1.1)
    lines(c, 11.4, 1.35, ["shows only what lies", "over the meter itself"])
    c.arrow((4.2, 1.5), (6.8, 1.5), color=DISTURB, width=1.5)
    words(c, 5.5, 1.9, "one current for all", DISTURB)
