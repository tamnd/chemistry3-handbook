"""Q1, Chapter 3, fig:ope-sharp-energy-stands-still. Level 2 of a box of 1 nm at four moments of one turn: the hand, the two parts, and the square."""

from _q1_03 import E2, IMAG, INK, PLANCK, REAL, SQUARE, W95, cloud, graph, hand, hard, line, math, page, square, text

from chb.figlib import figure

H = 2.6
TURN = PLANCK / E2
assert round(TURN, 2) == 2.75
PARTS = (0, 1 / 8, 1 / 4, 3 / 8)


@figure("q1-03-sharp-energy-stands-still", size=(W95, H), kind="graph",
        alt="Four columns for four moments. The hand points to the right, then down to the right, then down, then down to the left. In the box the full curve shrinks and turns over while the dashed curve grows and shrinks. In "
            "the lowest row the square has the same two hills each time.")
def still(c):
    page(c, W95, H)
    for i, part in enumerate(PARTS):
        x0 = 0.3 + 3.2 * i
        x1 = x0 + 2.65
        a = -2 * math.pi * part
        text(c, (x0 + x1) / 2, 6.25, f"{part * TURN:.2f} fs" if part else "start", INK)
        hand(c, (x0 + x1) / 2, 5.45, 0.42, math.degrees(a))
        base = 3.55
        hard(c, x0, x1, base - 1.0, base + 1.0, w=0.12)
        line(c, x0, x1, base)
        c.path(graph(lambda u: math.cos(a) * math.sin(2 * math.pi * u), x0, x1, base, 0.85), color=REAL, width=1.7)
        c.path(graph(lambda u: math.sin(a) * math.sin(2 * math.pi * u), x0, x1, base, 0.85), color=IMAG, width=1.5, dash="dashed")
        hard(c, x0, x1, 0.95, 2.2, w=0.12)
        cloud(c, square(2), x0, x1, 0.95, 0.5)
    text(c, 6.4, 0.4, r"the square $\lvert\Psi\rvert^2$ is the same at each moment", SQUARE)
