"""O2, Chapter 9, fig:bnz-error-bars. The heats on one line, and four places of the line through a glass that makes them larger."""

import math

from _o2_09 import HEAT, OUT, WRONG, page, words

from chb.figlib import FULL, figure, tint

H = 3.05
X0, UNIT = 0.7, 12.0 / 400
GLASS, R = 0.36, 1.28                                  # cm for 1 kJ/mol in a glass, and its radius


@figure("o2-09-error-bars-on-1936", size=(FULL, H), aspect="auto", kind="graph",
        alt="A line from 0 to 400 kJ/mol with four marks at 118.6, 205.3, 229.6 and 355.8. Under each mark is a round glass that shows it larger, with its error bar: 0.42, 0.63, "
            "0.42 and 1.26 kJ/mol. The last mark is dashed, because it is three times the first one.")
def bars(c):
    page(c, FULL, H)
    y, low = 5.95, 2.4
    c.path([(X0, y), (X0 + 400 * UNIT, y)], color="ink", width=1.2)
    for v in range(0, 401, 100):
        c.path([(X0 + v * UNIT, y), (X0 + v * UNIT, y + 0.14)], color="ink", width=0.9)
        words(c, X0 + v * UNIT, y + 0.45, f"${v}$", "muted")
    words(c, X0, y + 1.25, "heat with hydrogen, in kJ/mol", OUT, "right")
    words(c, X0 + 400 * UNIT, y + 1.25, "one mark in a glass is 1 kJ/mol", "muted", "left")
    e = HEAT["cyclohexene"][1]
    marks = ((*HEAT["cyclohexene"], "cyclohexene", OUT, 2.0), (*HEAT["benzene"], "benzene", OUT, 5.05), (*HEAT["cyclohexa-1,3-diene"], "the diene", OUT, 8.1),
             (3 * HEAT["cyclohexene"][0], 3 * e, "three times", WRONG, 11.6))
    for v, half, name, colour, gx in marks:
        x = X0 + v * UNIT
        dash = "dashed" if colour == WRONG else "solid"
        c.path([(x, y - 0.3), (x, y + 0.3)], color=colour, width=1.4)
        for s in (-1, 1):
            c.path([(x, y - 0.32), (gx + s * R * 0.72, low + R * 0.7)], color="muted", width=0.5, dash="dotted")
        c.circle((gx, low), R, color="muted", width=1.4, fill=tint(colour, 0.94), layer=0)
        n = math.floor(R / GLASS)
        for k in range(-n + 1, n):
            c.path([(gx + k * GLASS, low - 0.5), (gx + k * GLASS, low - 0.4)], color="muted", width=0.6)
        c.path([(gx - 0.93 * R, low - 0.5), (gx + 0.93 * R, low - 0.5)], color="muted", width=0.8)
        c.path([(gx, low - 0.5), (gx, low + 0.35)], color=colour, width=1.6, dash=dash)
        w = half * GLASS
        c.path([(gx - w, low), (gx + w, low)], color="ink", width=1.4)
        for s in (-1, 1):
            c.path([(gx + s * w, low - 0.13), (gx + s * w, low + 0.13)], color="ink", width=1.4)
        words(c, gx, low + 0.68, f"${v:.1f}$", colour)
        words(c, gx, 0.78, rf"$\pm\,{half:.2f}$" if half != e * 3 else rf"$3\times 0.42 = {half:.2f}$")
        words(c, gx, 0.33, name, "muted")


