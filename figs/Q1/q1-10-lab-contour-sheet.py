"""Q1, Chapter 10, fig:ion-lab-sheet. Two sheets with squares for the lab: a quarter of the cloud, half atoms and sum, at 2.5 bohr."""

from _q1_10 import BACK, FILL, FULL, GREY, INK, ION, SQUARE, cut, figure, lines, math, np, page, proton, text, tint

H = 3.6
R, A = 2.5, 0.625                                                 # bohr: the distance and the side of a square
K = 1.62                                                          # cm for a bohr
SETS = (("half an atom at each proton", ION.cloud("half", R)), ("the sum", ION.cloud("sum", R)))
VALUES = (120, 60, 30, 15, 7.5, 3.75, 1.9, 0.9, 0.5, 0.2, 0.1)
MID = [[round(1000 * cut(d, A * (i + 0.5), A * 0.5), 1) for i in range(2)] for _, d in SETS]
assert MID == [[28.6, 67.7], [36.1, 61.8]]


@figure("q1-10-lab-contour-sheet", size=(FULL, H), kind="graph",
        alt="Two sheets side by side. Each is a strip of two columns and seven rows of squares with contour lines. Proton B sits at the lower right corner, with the density there, 160 on the left sheet and 128 on the right one, and the middle of the ion at the lower left corner. The lines have the numbers 120, 60, 30, 15 and so on, each half of the one before, from the proton upwards.")
def sheet(c):
    page(c, FULL, H)
    for k, (name, d) in enumerate(SETS):
        x0, y0 = 2.7 + 6.75 * k, 0.95
        at = lambda z, r, x0=x0, y0=y0: (x0 + K * z, y0 + K * r)
        for j in range(8):
            c.segment(at(0, A * j), at(2 * A, A * j), color=GREY, width=0.45, layer=BACK)
            if j < 7:
                text(c, *at(0, A * (j + 0.5)), str(j + 1), "#4B5563", "left", gap=4)
        for i in range(3):
            c.segment(at(A * i, 0), at(A * i, 7 * A), color=GREY, width=0.45, layer=BACK)
        for n in VALUES:
            v = VALUES[0] / 2 ** VALUES.index(n) / 1000
            for p in lines(d, v, (0, 2 * A, 0, 7 * A), 160):
                c.path([at(*q) for q in p], color=SQUARE, width=1.1)
                right = [q for q in p if q[0] > 2 * A - 1e-6]
                if right and max(q[1] for q in right) > 0.1:
                    c.label(at(*max(right, key=lambda q: q[1])), f"{n:g}", pos="right", gap=3, size="footnotesize", color=SQUARE)
        proton(c, *at(2 * A, 0), 0.08)
        text(c, at(2 * A, 0)[0], y0 - 0.1, f"B: {1000 * cut(d, R / 2):.0f}", SQUARE, "below", gap=2)
        text(c, *at(0, 0), "middle", pos="below", gap=4)
        text(c, at(A, 0)[0], y0 + K * 7 * A + 0.38, name, size="small")
        text(c, x0 - 0.55, y0 + K * 7 * A - 0.1, "row", "#4B5563", "left", gap=2)
    assert np and math and FILL is not None and INK and tint
