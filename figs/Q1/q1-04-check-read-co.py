"""Q1, Chapter 4, fig:vib-check-read-co. The first five lines of a second gas (HCl), computed from its constants for a rigid molecule."""

from _q1_04 import C, INK, MOST, TOTAL, con, frame, page, text

from chb.figlib import figure

H = 1.9
STEP = 2 * (con("HCl", "be") - con("HCl", "alphae") / 2) * C * 100 / 1e9
assert round(STEP) == 626


@figure("q1-04-check-read-co", size=(MOST, H), kind="spectrum",
        alt="Five upright lines at equal distances on a scale of frequency from 0 to 3,500 gigahertz. The first lies a little above 600 and the fifth a little above 3,100.")
def second(c):
    page(c, MOST, H)
    f = frame(c, (0, 3500), (0, 1), (0.8, 0.95, 10.4, 3.9))
    f.axes(r"\mathrm{frequency}", r"\mathrm{lines}", r"\mathrm{GHz}", xticks=tuple(range(0, 3501, 500)), xticklabels=["0", "500", "1{,}000", "1{,}500", "2{,}000", "2{,}500", "3{,}000", "3{,}500"], yticks=(), over=(0.1, 0.25))
    for k in range(1, 6):
        c.segment(f(k * STEP, 0), f(k * STEP, 0.85), color=TOTAL, width=2.4)
    text(c, *f(3400, 0.95), "a second gas", INK, "left", gap=0)
