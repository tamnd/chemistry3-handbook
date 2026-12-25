"""P5, Chapter 8, fig:fcp-check-hot. Six measured bands of iodine to sort."""

from _p5_08 import FULL, LOST, Frame, axes, figure, num, page, say, says
from _p5_iodine import bands

WIDE, H = 0.95 * FULL, 2.5


@figure("p5-08-check-hot-row", size=(WIDE, H), kind="spectrum",
        alt="Six bands of iodine as sticks at 17,674, 17,765, 17,797, 17,854, 17,889 and 17,979 per centimetre. The sticks at 17,797, 17,889 and 17,979 have heights of about 2.0, 2.6 and 3.0, the other three 2.1, 2.2 and 2.5.")
def draw(c):
    page(c, WIDE, H)
    f = Frame(c, (17620, 18020), (0, 3.6), (0.9, 1.15, 12.4, 5.3))
    axes(c, f, (17650, 17700, 17750, 17800, 17850, 17900, 17950, 18000), (0, 1, 2, 3))
    row = [bands(1, True)[v] for v in (20, 21, 22)] + [bands(0, True)[v] for v in (19, 20, 21)]
    for k, h in row:
        p = f(k, 1e18 * h)
        c.segment(f(k, 0), p, color=LOST, width=2.6)
        say(c, p[0], p[1] + 0.24, num(k), pos="center")
    say(c, 0.9, 5.75, "height in 10⁻¹⁸ cm²", color="mutedtext")
    say(c, 0.9, 0.35, "wavenumber in cm⁻¹", color="mutedtext")
    says(c, 12.4, 0.35, "measured at 295 K")
