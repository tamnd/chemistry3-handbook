"""Q1, Chapter 2, fig:box-check-runaway. Two trial energies in the well with walls of 5 eV: 0.20 eV and 0.60 eV. The energies are not told in the picture."""

from _q1_02 import FULL, INK, SOFT, block, frame, page, shoot, text, wave

from chb.figlib import figure

H = 2.3
TRIES = (0.20, 0.60)
assert TRIES[0] < SOFT[0] < TRIES[1] < SOFT[1]


@figure("q1-02-check-runaway", size=(FULL, H), kind="graph",
        alt="Two curves in the same well, each begins small in the left wall and has a hill in the well. Curve 1 has no node and runs up in the right wall. Curve 2 goes through zero once and runs down there.")
def runaway(c):
    page(c, FULL, H)
    for k, energy in enumerate(TRIES):
        f = frame(c, (-1.0, 1.0), (-1.4, 1.6), (0.4 + 6.6 * k, 0.4, 6.3 + 6.6 * k, 5.1))
        for a, b in ((-1.0, -0.5), (0.5, 1.0)):
            block(c, f(a, 0)[0], f(0, -1.4)[1], f(b, 0)[0], f(0, 1.6)[1], k=0.9)
        xs, ys = shoot(energy, lambda x: 0.0 if abs(x) < 0.5 else 5.0, -1.0, 1.0, (1.0, 11.0))
        top = max(y for x, y in zip(xs, ys) if abs(x) < 0.5)
        pts = [(x, y / top) for x, y in zip(xs, ys) if -1.4 < y / top < 1.6][::10]
        c.segment(f(-1, 0), f(1, 0), color=INK, width=0.6)
        wave(c, [f(*p) for p in pts], f(0, 0)[1])
        text(c, *f(0, 1.6), f"curve {k + 1}", INK, "above", gap=3)
