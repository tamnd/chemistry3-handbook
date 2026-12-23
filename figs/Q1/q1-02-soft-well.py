"""Q1, Chapter 2, fig:box-soft-well. A well of 1 nm with walls of 5 eV, and the function of its level 3."""

from _q1_02 import INK, MOST, POTENTIAL, SOFT, TOTAL, WALL, block, frame, np, page, soft, text, upright, wave

from chb.figlib import figure

H = 3.1
E, G = soft(1.0, 5.0, 3)
assert abs(E - SOFT[2]) < 1e-9


@figure("q1-02-soft-well", size=(MOST, H), kind="graph",
        alt="A well 1 nanometre wide with walls 5 electronvolts high on an energy axis. The function of a level at 2.38 electronvolts has a hill, a valley and a hill inside, always bent toward its axis. In the walls "
            "it bends away from the axis and falls to zero. Two dots mark the edges, where the curve goes on smoothly.")
def well(c):
    page(c, MOST, H)
    f = frame(c, (-1.0, 1.0), (0, 5.6), (1.0, 0.9, 11.8, 6.9))
    y5, y0 = f(0, 5)[1], f(0, 0)[1]
    for a, b in ((-1.0, -0.5), (0.5, 1.0)):
        block(c, f(a, 0)[0], y0, f(b, 0)[0], y5)
    c.path([f(-1, 5), f(-0.5, 5), f(-0.5, 0), f(0.5, 0), f(0.5, 5), f(1, 5)], color=POTENTIAL, width=1.8)
    upright(c, f, (0, 1, 2, 3, 4, 5), grid=False)
    base = f(0, E)[1]
    c.segment(f(-1, E), f(1, E), color=TOTAL, width=0.8)
    height = lambda x: (f(x, 0)[0], base - 0.95 * G(x) / G(0))
    wave(c, [height(x) for x in np.linspace(-1, 1, 321)], base)
    for x in (-0.5, 0.5):
        c.point(height(x), color=INK, r=2.0)
    text(c, *f(0, 4.35), "bends toward the axis", INK)
    text(c, *f(0.75, 5), "bends away from it", INK, "above", gap=4)
    for s in (-1, 1):
        c.arrow(f(0.12 * s, -0.38), f(0.5 * s, -0.38), color=WALL, width=0.8)
    text(c, *f(0, -0.38), "1 nm", INK)
