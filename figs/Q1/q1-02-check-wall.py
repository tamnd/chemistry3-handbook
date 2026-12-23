"""Q1, Chapter 2, fig:box-check-wall. A wall, one that is twice as high above the energy, and one that is twice as thick."""

from _q1_02 import FULL, HBAR2, INK, PLUS, POTENTIAL, TOTAL, block, frame, math, np, page, text

from chb.figlib import figure

H = 2.4
WALLS = ((4.0, 0.1, "a wall"), (8.0, 0.1, "twice as high"), (4.0, 0.2, "twice as thick"))


@figure("q1-02-check-wall", size=(FULL, H), kind="graph",
        alt="Three walls on one line of energy. The second is twice as high above the line as the first, the third is twice as thick. A curve comes to the left edge of each wall at the same height and falls inside. Behind each wall "
            "is a question mark.")
def walls(c):
    page(c, FULL, H)
    for i, (v, d, name) in enumerate(WALLS):
        f = frame(c, (-0.12, 0.38), (-0.8, 8.6), (0.35 + 4.4 * i, 0.75, 4.25 + 4.4 * i, 5.8))
        base = f(0, 0)[1]
        block(c, f(0, 0)[0], f(0, -0.8)[1], f(d, 0)[0], f(0, v)[1], k=0.88)
        c.path([f(-0.12, -0.8), f(0, -0.8), f(0, v), f(d, v), f(d, -0.8), f(0.38, -0.8)], color=POTENTIAL, width=1.5)
        c.segment(f(-0.12, 0), f(0.38, 0), color=TOTAL, width=0.8)
        q = math.sqrt(v / HBAR2)
        reach = 0.45 * d                                           # only the first part, so that the answer is not given
        c.path([(f(x, 0)[0], base + 1.7 * math.exp(-q * x)) for x in np.linspace(0, reach, 40)], color=PLUS, width=1.8)
        text(c, *f(d + 0.13, 1.6), "?", INK, size="Large")
        text(c, *f(0.13, -0.8), name, INK, "below", gap=5)
