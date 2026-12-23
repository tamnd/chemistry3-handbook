"""A1, Chapter 7, fig:edt-summary. One claw and the four things round it: metal, protons, dye, and buffer or mask."""

from _a1_07 import AL, CA, GREY, INK, STRUT, claw, dye, metal, page, tint

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("a1-07-summary-who-holds-what", size=(FULL, 3.2), aspect="auto", kind="drawing",
        alt="A claw with six empty hands in the middle. An arrow brings a calcium ion into it. Protons sit in it at a low pH. A dye with magnesium stands to the right. A metal in a mask stands below on the right.")
def who(c):
    page(c, FULL, 3.2)
    x, y = 6.73, 4.1
    claw(c, x, y, 1.55, turn=90)
    c.text((x, 2.05), STRUT + "the claw: EDTA")
    metal(c, 1.7, 6.5, "Ca", 0.5, "\\mathrm{Ca}")
    c.arrow((2.5, 6.25), (4.9, 5.0), width=1.6, color=CA)
    c.text((2.4, 7.05), STRUT + "the metal goes in", pos="right", gap=0, color=CA)
    c.text((2.4, 6.6), STRUT + "one for one", pos="right", gap=0, color="mutedtext")
    for px, py in ((1.35, 2.6), (2.05, 2.75)):
        c.circle((px, py), 0.24, n=24, fill=INK, color=INK, width=0.5)
        c.text((px, py), "H", color="white", size="footnotesize", tick=True)
    c.arrow((2.5, 2.8), (4.95, 3.55), width=1.6, color=INK)
    c.text((0.6, 1.95), STRUT + "protons take hands", pos="right", gap=0)
    c.text((0.6, 1.5), STRUT + "when the pH is low", pos="right", gap=0, color="mutedtext")
    dye(c, 10.6, 6.2, 0.42, holds="Mg")
    c.arrow((9.95, 6.0), (8.5, 5.15), width=1.6, color="#B0204C", dash="dashed")
    c.text((10.0, 7.35), STRUT + "the dye lets go last", pos="right", gap=0, color="#B0204C")
    c.text((10.0, 5.3), STRUT + "red with metal,", pos="right", gap=0, color="mutedtext")
    c.text((10.0, 4.85), STRUT + "blue without", pos="right", gap=0, color="mutedtext")
    c.circle((10.6, 2.75), 0.5, n=40, fill=tint(AL, 0.9), color=GREY, width=2.6)
    metal(c, 10.6, 2.75, "Al", 0.24)
    c.segment((10.0, 2.95), (8.55, 3.5), color=GREY, width=1.6, dash="dashed")
    c.segment((9.17, 3.0), (9.37, 3.45), color=GREY, width=1.8)
    c.text((9.2, 1.85), STRUT + "a mask or the buffer", pos="right", gap=0, color=GREY)
    c.text((9.2, 1.4), STRUT + "holds a metal back", pos="right", gap=0, color="mutedtext")
    c.segment((3.2, 1.0), (10.3, 1.0), color="#9AA3AF", width=0.6)
    c.text((x, 0.55), STRUT + "all of it in one number: $K' = \\alpha K$", color="mutedtext")
