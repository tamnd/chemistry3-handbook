"""T1, Chapter 8, Section 4. Steam before and after a valve: the pressure falls, the enthalpy stays."""

from _t1 import ENERGY, dotted_box, page, tint, words
from _t1_08 import MASS, panel, rect

from chb.figlib import FULL, figure

H = 2.4
ROWS = (("Pressure", "10 bar", "1 bar"), ("Temperature", "180 °C", "150 °C"), ("Enthalpy", "2777 kJ/kg", "2777 kJ/kg"))


@figure("t1-08-valve-does-nothing", size=(FULL, H), kind="apparatus",
        alt="Steam in a pipe with a narrow place, a valve, and a line round it. Two places away from the valve are marked. Before it: 10 bar, 180 degrees Celsius, 2777 kilojoules for one kilogram. After it: 1 bar, 150 degrees, and again 2777 kilojoules for one kilogram.")
def way(c):
    page(c, FULL, H)
    y, r, m = 1.65, 0.6, 6.73
    up = [(0.5, y + r), (m - 0.9, y + r), (m - 0.12, y + 0.14), (m + 0.12, y + 0.14), (m + 0.9, y + r), (12.96, y + r)]
    low = [(a, 2 * y - b) for a, b in up]
    c.path([*up, *reversed(low)], closed=True, color=None, fill=tint(ENERGY, 0.88))
    c.path(up, width=1.4)
    c.path(low, width=1.4)
    c.path([(m - 0.7, y + r + 0.0), (m, y + 0.14), (m + 0.7, y + r)], width=0.8)
    c.segment((m, y + 0.14), (m, y + 1.25), width=1.8)
    c.segment((m - 0.35, y + 1.25), (m + 0.35, y + 1.25), width=2.0)
    dotted_box(c, m - 2.0, 0.55, m + 2.0, 3.2)
    c.arrow((0.75, y), (2.1, y), color=MASS, width=1.6)
    c.arrow((11.3, y), (12.7, y), color=MASS, width=1.6)
    for x, name, k in ((3.2, "before", 1), (10.26, "after", 2)):
        c.segment((x, y - r), (x, y + r), color="mutedtext", width=0.9, dash="dashed")
        panel(c, x - 2.6, 3.45, x + 2.6, 5.95, name)
        c.segment((x, y + r), (x, 3.45), color="mutedtext", width=0.7)
        for i, row in enumerate(ROWS):
            colour = ENERGY if i == 2 else "ink"
            words(c, x + 0.05, 5.1 - 0.55 * i, row[0], pos="left", colour=colour)
            words(c, x + 0.25, 5.1 - 0.55 * i, row[k], pos="right", colour=colour)
    words(c, m, 4.0, "$=$", colour=ENERGY, size="large")
    assert rect
