"""Q1, Chapter 6, fig:spi-magnet-after-magnet. Up along z, then a question along x, then one along z again."""

from _q1_06 import FULL, INK, SQUARE, beam, magnet, page, share, stop, text

from chb.figlib import figure

H = 2.1
HALF = round(800 * share(90))
assert HALF == 400 and round(HALF * share(90)) == 200


@figure("q1-06-magnet-after-magnet", size=(FULL, H), kind="apparatus",
        alt="Three boxes in a row. The first asks along z, and its lower beam is stopped. 800 atoms go on to the second, which asks along x. 400 of them are stopped and 400 go on to the third, "
            "which asks along z again. There 200 go up and 200 go down.")
def three(c):
    page(c, FULL, H)
    y, xs = 2.75, (2.6, 6.3, 10.0)
    up, down = y + 0.42, y - 0.42
    beam(c, (0.4, y), (1.82, y))
    text(c, 1.05, y, "atoms", INK, "above", gap=4)
    for x, a, w in zip(xs, (0, 90, 0), ("along $z$", "along $x$", "along $z$")):
        magnet(c, x, y, a, h=1.7, name=w)
    for x, n in zip(xs[:2], (800, HALF)):
        beam(c, (x + 0.78, up), (x + 2.92, up))
        text(c, x + 1.85, up, str(n), INK, "above", gap=4)
        c.segment((x + 0.78, down), (x + 1.5, down), color=SQUARE, width=1.6)
        stop(c, x + 1.52, down)
    text(c, xs[0] + 1.55, down - 0.18, "stopped", INK, "below", gap=3)
    text(c, xs[1] + 1.85, down - 0.18, "400 stopped", INK, "below", gap=3)
    for v, w in ((up, "200 up"), (down, "200 down")):
        beam(c, (xs[2] + 0.78, v), (xs[2] + 1.75, v))
        text(c, xs[2] + 1.8, v, w, INK, "right", gap=2)
    text(c, xs[1], 0.75, "The first magnet let only atoms pass that are up along $z$.", INK)
