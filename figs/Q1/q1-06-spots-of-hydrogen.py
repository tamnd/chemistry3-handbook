"""Q1, Chapter 6, fig:spi-spots-of-hydrogen. Small magnets in all directions fill the plate evenly between two ends; a spin gives two spots."""

from _q1_06 import GREY, INK, MOST, SQUARE, area, frame, math, np, page, text

from chb.figlib import figure

H = 2.6
WIDTH = 0.12                                       # the width of the beam, in units of the largest shift
G = lambda u: math.exp(-u * u / (2 * WIDTH ** 2)) / (WIDTH * math.sqrt(2 * math.pi))
STEP = lambda u: 0.5 * (1 + math.erf(u / (WIDTH * math.sqrt(2))))
EVEN = lambda z: (STEP(z + 1) - STEP(z - 1)) / 2   # all heights between -1 and 1 equally often: the shadows of arrows in all directions
TWO = lambda z: (G(z - 1) + G(z + 1)) / 2
ZS = np.linspace(-1.7, 1.7, 341)
assert all(abs(sum(f(z) for z in ZS) * (ZS[1] - ZS[0]) - 1) < 1e-3 for f in (EVEN, TWO))


@figure("q1-06-spots-of-hydrogen", size=(MOST, H), kind="graph",
        alt="Two curves over the height on the plate. The grey one is flat between the two ends and falls to zero outside. The purple one has two narrow hills, one at each end, and is zero in the middle.")
def hydrogen(c):
    page(c, MOST, H)
    f = frame(c, (-1.7, 1.7), (0, 1.85), (1.0, 1.05, 11.4, 5.6))
    area(c, f, [(-1.7, 0), *((z, EVEN(z)) for z in ZS), (1.7, 0)], GREY, 0.75)
    c.path([f(z, EVEN(z)) for z in ZS], color=GREY, width=1.4, dash="dashed")
    c.path([f(z, TWO(z)) for z in ZS], color=SQUARE, width=2.0)
    c.segment(f(-1.7, 0), f(1.7, 0), color=INK, width=0.8)
    c.path([f(-1.7, 0), f(-1.7, 1.95)], color=INK, width=0.6, arrow="->")
    text(c, *f(-1.7, 1.95), "atoms", INK, "right", gap=4)
    for z, w in ((-1, "lower end"), (0, "middle"), (1, "upper end")):
        c.tick(f(z, 0), (0, 1))
        text(c, *f(z, 0), w, INK, "below", gap=4)
    text(c, *(f(0, 0) - np.array([0, 0.45])), "height on the plate", INK, "below", gap=3)
    text(c, *f(0, 0.5), "magnets in all directions", INK, "above", gap=3)
    text(c, *f(0.0, 1.4), "a spin: two spots", SQUARE)
    for s in (-1, 1):
        c.arrow(f(s * 0.45, 1.4), f(s * 0.82, 1.4), color=SQUARE, width=0.9)
