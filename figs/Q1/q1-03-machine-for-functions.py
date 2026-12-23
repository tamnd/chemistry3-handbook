"""Q1, Chapter 3, fig:ope-machine-for-functions. The operator of the energy as a machine with two parts: one takes the bend, one multiplies by V."""

from _q1_03 import FILL, INK, KINETIC, POTENTIAL, TOTAL, W95, graph, line, math, page, text, tint, wave

from chb.figlib import figure

H = 1.95
BELL = lambda u: math.exp(-((u - 0.5) / 0.17) ** 2)
BEND = lambda u: BELL(u) * (1 - 2 * ((u - 0.5) / 0.17) ** 2)       # minus the second derivative of the bell, with the height 1
FLOOR = lambda u: 1.6 * (u - 0.5) ** 2 / 0.0625                    # the potential, invented
OUT = lambda u: 0.62 * BEND(u) + 0.3 * FLOOR(u) * BELL(u)


@figure("q1-03-machine-for-functions", size=(W95, H), kind="drawing",
        alt="A hill on the left goes by an arrow into a large box with the name H. In the box the way splits: the upper part takes the bend, the lower part multiplies by V at each place. Both ways meet at a plus sign, "
            "and another curve comes out on the right: a hill with a shallow dip on each side.")
def machine(c):
    page(c, W95, H)
    line(c, 0.1, 2.7, 2.1)
    wave(c, graph(BELL, 0.1, 2.7, 2.1, 1.5), 2.1)
    text(c, 1.4, 1.45, r"in: $\psi$", INK)
    c.rounded_rect(3.7, 0.35, 9.0, 4.35, 0.2, color=TOTAL, fill=tint(TOTAL, 0.95), width=1.2, layer=FILL)
    text(c, 6.35, 4.63, r"the machine $\hat H$", INK)
    for y, name, words, col in ((3.35, r"$\hat T$", "takes the bend", KINETIC), (1.35, r"$\hat V$", r"times $V(x)$", POTENTIAL)):
        c.rounded_rect(4.75, y - 0.62, 7.65, y + 0.62, 0.12, color=col, fill="white", width=1.0)
        text(c, 6.2, y + 0.24, name, col, size="normalsize")
        text(c, 6.2, y - 0.28, words, INK)
        c.path([(4.2, 2.35), (4.2, y), (4.72, y)], color=INK, width=0.9, arrow="->")
        c.path([(7.65, y), (8.3, y), (8.3, 2.35 + (0.27 if y > 2 else -0.27))], color=INK, width=0.9, arrow="->")
    c.arrow((2.9, 2.35), (4.2, 2.35), color=INK, width=1.1)
    c.circle((8.3, 2.35), 0.22, n=40, color=INK, fill="white", width=0.9)
    text(c, 8.3, 2.35, "+", INK, gap=0)
    c.arrow((8.52, 2.35), (9.85, 2.35), color=INK, width=1.1)
    line(c, 10.1, 12.7, 2.1)
    wave(c, graph(OUT, 10.1, 12.7, 2.1, 1.7), 2.1)
    text(c, 11.4, 1.0, r"out: $\hat H\psi$", INK)
