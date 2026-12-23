"""Q1, Chapter 2, fig:box-find-the-level, the still picture of interactive/find-the-level: a trial energy of 0.90 eV in the well with walls of 5 eV."""

from _q1_02 import INK, MOST, SOFT, block, frame, page, shoot, text, wave

from chb.figlib import figure

H = 2.6
E = 0.90
assert SOFT[0] < E < SOFT[1]


@figure("q1-02-find-the-level", size=(MOST, H), kind="graph",
        alt="A well of 1 nanometre between two grey walls. A curve for the trial energy 0.90 electronvolts comes out of the left wall, makes a hill, goes through zero once, and in the right wall it runs away downward.")
def trial(c):
    page(c, MOST, H)
    f = frame(c, (-1.0, 1.0), (-1.5, 1.3), (0.5, 0.95, 8.6, 6.1))
    for a, b in ((-1.0, -0.5), (0.5, 1.0)):
        block(c, f(a, 0)[0], f(0, -1.5)[1], f(b, 0)[0], f(0, 1.3)[1], k=0.9)
    xs, ys = shoot(E, lambda x: 0.0 if abs(x) < 0.5 else 5.0, -1.0, 1.0, (1.0, 10.4))
    top = max(y for x, y in zip(xs, ys) if abs(x) < 0.5)
    pts = [(x, y / top) for x, y in zip(xs, ys) if y / top > -1.5][::10]
    c.segment(f(-1, 0), f(1, 0), color=INK, width=0.6)
    wave(c, [f(*p) for p in pts], f(0, 0)[1])
    for x in (-0.5, 0, 0.5):
        c.tick(f(x, -1.5), (0, 1))
        text(c, *f(x, -1.5), f"${x:g}$", INK, "below", gap=4)
    text(c, *f(0, -1.5) - (0, 0.42), "place in nm", INK, "below", gap=2)
    text(c, 9.0, 5.2, "trial: 0.90 eV", INK, "right", gap=0, size="normalsize")
    text(c, 9.0, 4.5, "nodes: 1", INK, "right", gap=0)
    text(c, 9.0, 4.0, "tail: runs away", INK, "right", gap=0)
