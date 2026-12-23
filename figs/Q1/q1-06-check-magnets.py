"""Q1, Chapter 6, fig:spi-check-magnets. For the check: three magnets at 0, 60 and 120 degrees, the lower beam of each is stopped."""

from _q1_06 import FULL, INK, SQUARE, beam, magnet, page, share, stop, text

from chb.figlib import figure

H = 1.9
assert round(1600 * share(60) * share(60)) == 900 and round(1600 * share(120)) == 400


@figure("q1-06-check-magnets", size=(FULL, H), kind="apparatus",
        alt="Three boxes in a row with arrows at 0, 60 and 120 degrees. The lower beam of each is stopped. Sixteen hundred atoms leave the first box, and a question mark stands behind the third.")
def three(c):
    page(c, FULL, H)
    y, xs = 2.3, (2.4, 6.2, 10.0)
    beam(c, (0.3, y), (1.62, y))
    for x, a in zip(xs, (0, 60, 120)):
        magnet(c, x, y, a, h=1.7, name=f"{a}°")
        end = x + 3.02 if x < xs[2] else x + 1.9
        beam(c, (x + 0.78, y + 0.42), (end, y + 0.42))
        c.segment((x + 0.78, y - 0.42), (x + 1.5, y - 0.42), color=SQUARE, width=1.6)
        stop(c, x + 1.52, y - 0.42)
    text(c, xs[0] + 1.9, y + 0.42, "1600", INK, "above", gap=4)
    text(c, xs[2] + 1.95, y + 0.42, "?", INK, "right", gap=3, size="large")
