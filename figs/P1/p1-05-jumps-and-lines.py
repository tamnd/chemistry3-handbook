"""P1, Chapter 5, fig:lin-jumps-and-lines. Four levels of hydrogen, all six jumps between them, and the six lines that
they give, on a logarithmic axis. The still picture of interactive/jumps-and-lines."""

import math

from _p1_05 import NIGHT, colour, level, line_h

from chb.figlib import BACK, FULL, figure

COLOURS = "real"   # dark mode of the site keeps them

JUMPS = [(n1, n2) for n1 in (1, 2, 3) for n2 in range(n1 + 1, 5)]
assert len(JUMPS) == 6 and [round(line_h(*j)) for j in JUMPS] == [122, 103, 97, 656, 486, 1876]
HUE = {656: colour(656), 486: colour(486)}


@figure("p1-05-jumps-and-lines", size=(FULL, 3.4), kind="spectrum",
        alt="Four levels of hydrogen, drawn with a gap between the first and the second. Six arrows join them: three end on "
            "level 1, two on level 2 and one on level 3. Below, a dark strip from 80 to 2500 nanometres has six lines, at "
            "97, 103, 122, 486, 656 and 1876 nanometres, and each arrow has the number of its line.")
def jumps_and_lines(c):
    ys = {1: 1.9, **{n: 6.4 + 0.95 * level(n) for n in (2, 3, 4)}}
    for n, y in ys.items():
        c.segment((1.4, y), (11.9, y), color="ink", width=1.4)
        c.label((11.9, y), f"n = {n}", pos="right", gap=5, size="footnotesize")
        c.text((1.4, y), f"{level(n):.3f}".replace("-", "−") + " eV", pos="left", gap=5, size="footnotesize")
    for x in (1.4, 11.9):
        c.path([(x, ys[1]), (x, 2.35), (x - 0.12, 2.42), (x + 0.12, 2.54), (x, 2.61), (x, ys[2])], color="muted", width=0.5)
    lo, hi = math.log(80), math.log(2500)

    def x_of(w):
        return 0.2 + 13.0 * (math.log(w) - lo) / (hi - lo)

    c.polygon([(0.2, 0), (13.2, 0), (13.2, 0.8), (0.2, 0.8)], color=None, fill=NIGHT, layer=BACK)
    for i, (n1, n2) in enumerate(JUMPS):
        w = line_h(n1, n2)
        col = HUE.get(round(w), "#7C6BC4" if w < 380 else "#A3543F")
        x = 2.3 + 1.75 * i
        c.arrow((x, ys[n2]), (x, ys[n1] + 0.04), color=col, width=1.8)
        c.text((x, ys[n1] + (0.62 if n1 == 1 else 0.33)), f"{w:.0f}", pos="right", gap=4, size="footnotesize")
        c.segment((x_of(w), 0), (x_of(w), 0.8), color=col if round(w) in HUE else "#B9A7E8" if w < 380 else "#C98A7A",
                  width=2.0)
        c.text((x_of(w) + {97: -0.22, 103: 0.06, 122: 0.2}.get(round(w), 0), 0.8), f"{w:.0f}", pos="above", gap=2,
               size="footnotesize")
    for t in (100, 200, 400, 700, 1000, 2000):
        c.segment((x_of(t), 0), (x_of(t), -0.1), color="ink", width=0.5)
        c.text((x_of(t), -0.1), str(t), pos="below", gap=3, size="footnotesize")
    c.text((6.7, -0.45), "wavelength in nm", pos="below", gap=3)
