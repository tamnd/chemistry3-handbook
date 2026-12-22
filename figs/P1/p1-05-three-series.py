"""P1, Chapter 5, fig:lin-three-series. The first three series of hydrogen on one logarithmic axis, computed with R_H."""

import math

from _p1_05 import NIGHT, R_H, Strip, colour, line_h

from chb.figlib import BACK, FULL, figure

COLOURS = "real"   # dark mode of the site keeps them

SERIES = ((1, "Lyman"), (2, "Balmer"), (3, "Paschen"))
ENDS = {n: n * n * 1e9 / R_H for n, _ in SERIES}
assert [round(ENDS[n], 1) for n in ENDS] == [91.2, 364.7, 820.6]
assert [round(line_h(n, n + 1), 1) for n in ENDS] == [121.6, 656.5, 1875.6]


@figure("p1-05-three-series", size=(FULL, 2.0), kind="spectrum",
        alt="A logarithmic scale of wavelength from 80 to 2000 nanometres with three groups of lines of hydrogen. The Lyman "
            "series lies between 91.2 and 121.6 nanometres, the Balmer series between 364.7 and 656.5, and the Paschen "
            "series between 820.6 and 1875.6. Only the part from 380 to 750 is visible.")
def three_series(c):
    lo, hi, wide = math.log(80), math.log(2100), 13.3

    def x(w):
        return wide * (math.log(w) - lo) / (hi - lo)

    c.polygon([(0, 0), (wide, 0), (wide, 1.2), (0, 1.2)], color=None, fill=NIGHT, layer=BACK)
    for n, name in SERIES:
        for m in range(n + 1, n + 25):
            w = line_h(n, m)
            c.segment((x(w), 0), (x(w), 1.2), color=colour(w, 0.95) if 400 < w < 750 else "#B9A7E8" if w < 400 else "#C98A7A",
                      width=max(0.35, 1.8 * ((n + 1) / m) ** 1.2))
        mid = (x(ENDS[n]) + x(line_h(n, n + 1))) / 2
        c.text((mid, 1.2), f"{name}, to {n}", pos="above", gap=4)
    for t in (100, 200, 300, 400, 500, 700, 1000, 2000):
        c.segment((x(t), 0), (x(t), -0.1), color="ink", width=0.5)
        c.text((x(t), -0.1), str(t), pos="below", gap=3, size="footnotesize")
    rainbow = Strip(c, 0, wide, -1.05, -0.85)
    for w in range(380, 750, 5):
        c.polygon([(x(w), rainbow.y0), (x(w + 5.5), rainbow.y0), (x(w + 5.5), rainbow.y1), (x(w), rainbow.y1)], color=None,
                  fill=colour(w), layer=BACK)
    c.text((x(380), -0.95), "you see this part", pos="left", gap=4, size="footnotesize")
    c.text((x(750), -0.95), "wavelength in nm", pos="right", gap=8)
