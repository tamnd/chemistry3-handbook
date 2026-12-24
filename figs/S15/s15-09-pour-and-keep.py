"""S15, Chapter 9, fig:mlr-pour-and-keep. The same 24 dots in 100, 200 and 400 mL, with a small window of one size. The still twin of
interactive/pour-and-keep."""

from _s15 import MARK, page
from _s15_09 import dots, spread, tank, words

from chb.figlib import FULL, figure

DOTS, WIDE, FIRST = 24, 3.2, 1.08                  # the dots, the width of the glass, and the height of 100 mL in cm
A, B = 1.28, 0.9                                  # the window: a third of the area of 100 mL
assert abs(A * B / (WIDE * FIRST) - 1 / 3) < 0.001


@figure("s15-09-pour-and-keep", size=(FULL, 2.7), kind="particles",
        alt="The same glass three times with 24 dots each. With 100 mL there are 8 dots in the small window, with 200 mL there are 4, and with 400 mL there are 2.")
def f(c):
    page(c, FULL, 2.7)
    y = 1.5
    for x, volume, seed in ((2.2, 100, 2), (6.67, 200, 6), (11.14, 400, 5)):
        level, inside = FIRST * volume / 100, DOTS * 100 // (3 * volume)
        tank(c, x, y, WIDE, 4.9, level)
        x0, y0 = x - A / 2, y + 0.09
        first = spread(inside, x0 + 0.12, y0 + 0.12, x0 + A - 0.12, y0 + B - 0.12, seed)
        rest = spread(DOTS - inside, x - WIDE / 2 + 0.17, y + 0.13, x + WIDE / 2 - 0.17, y + level - 0.13, seed,
                      out=(x0 - 0.13, y0 - 0.13, x0 + A + 0.13, y0 + B + 0.13), have=first)
        dots(c, [*first, *rest], 0.08)
        c.rounded_rect(x0, y0, x0 + A, y0 + B, 0.03, color=MARK, width=1.4)
        words(c, x, 0.98, [f"{volume} mL, {DOTS} dots", f"{inside} in the window"])
