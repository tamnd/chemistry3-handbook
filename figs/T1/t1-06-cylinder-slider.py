"""T1, Chapter 6, Section 2. Two bottles of 50 L at 25 °C and 100 bar: the ideal gas and methane. Each ball stands for 10 mol. The
moving figure is interactive/vap-cylinder-slider."""

from _t1 import page
from _t1_06 import GREY, METAL, WARM, tint, words

from chb.figlib import FULL, figure
from chb.figlib import particles as pt

H = 3.1
N = 100e5 * 0.050 / (8.314462618 * 298.15)
REAL = N / 0.8516
assert (round(N), round(REAL)) == (202, 237)
assert (f"{N * 16.043 / 1000:.2f}", f"{REAL * 16.043 / 1000:.2f}") == ("3.24", "3.80")


@figure("t1-06-cylinder-slider", size=(FULL, H), kind="particles",
        alt="Two steel bottles of the same size at 25 degrees Celsius and 100 bar. The left one, with the gas of the simple law, holds 20 balls for 202 moles, or 3.24 kilograms. The right one, with methane, holds 24 balls for 237 moles, or 3.80 kilograms.")
def way(c):
    page(c, FULL, H)
    words(c, 6.73, 7.4, "50 L, 25 °C, 100 bar")
    for x, n, colour, seed, name in ((2.2, N, GREY, 3, "the simple law"), (8.4, REAL, WARM, 9, "methane")):
        y0, y1, w = 2.2, 5.9, 2.9
        c.rounded_rect(x, y0, x + w, y1, 0.55, width=2.2, color=METAL, fill="white")
        c.path([(x + w / 2 - 0.28, y1), (x + w / 2 - 0.28, y1 + 0.35), (x + w / 2 + 0.28, y1 + 0.35), (x + w / 2 + 0.28, y1)], width=1.6, color=METAL,
               fill=tint(METAL, 0.4))
        c.segment((x + w / 2 - 0.5, y1 + 0.5), (x + w / 2 + 0.5, y1 + 0.5), width=2.0, color=METAL)
        r = 0.15
        for px, py, _ in pt.scatter([[(r, 0.0, 0.0)]] * round(n / 10), (x + 0.22, y0 + 0.25, x + w - 0.22, y1 - 0.25), seed=seed, gap=0.09):
            c.circle((px, py), r, color=colour, width=1.0, fill=tint(colour, 0.6))
        words(c, x + w / 2, 1.75, name, colour="ink")
        words(c, x + w / 2, 1.25, f"{n:.0f} mol, {n * 16.043 / 1000:.2f} kg")
    words(c, 6.73, 0.55, "each ball stands for 10 mol", colour="mutedtext")
