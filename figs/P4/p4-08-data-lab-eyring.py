"""P4, Chapter 8, fig:pas-data-lab-eyring. An empty sheet for the line of Eyring, with one point drawn."""

from _p4_08 import FULL, GAS, INK, SMALL, dots, frame, page, text

from chb.figlib import figure

H = 3.4


@figure("p4-08-data-lab-eyring", size=(FULL, H), kind="graph",
        alt="An empty sheet with a fine grid. The lower axis is 1000 over T from 2.95 to 3.40, with a second scale in degrees Celsius above. The other axis is the logarithm of k over T from "
            "minus 17 to minus 10. One point is drawn, for 45 degrees, at 3.143 and minus 13.37.")
def sheet(c):
    page(c, FULL, H)
    f = frame(c, (2.9, 3.4), (-17, -10), (1.15, 0.95, 11.35, 7.0))
    for i in range(51):
        x = 2.9 + i / 100
        c.segment(f(x, -17), f(x, -10), color="light", width=0.35)
    for i in range(36):
        c.segment(f(2.9, -17 + i / 5), f(3.4, -17 + i / 5), color="light", width=0.35)
    f.axes("1000/T", "", r"\mathrm{K}^{-1}", "", xticks=(2.9, 3.0, 3.1, 3.2, 3.3, 3.4), yticks=range(-17, -9), over=0.2)
    text(c, 0.3, 8.1, r"$\ln(k/T)$", "ink", "right", gap=0)
    for x, t in zip(GAS.x * 1e3, (25, 35, 45, 55, 65), strict=True):
        c.tick(f(x, -10), (0, 1), color=INK)
        c.text(f(x, -10), rf"{t}\,°C", pos="above", gap=4, size=SMALL, color=INK)
    dots(c, f, GAS.x[2:3] * 1e3, GAS.y[2:3], INK, 2.6)
    c.text(f(GAS.x[2] * 1e3, GAS.y[2]), "3.143 and −13.37", pos="right", gap=7, color=INK, size=SMALL)
