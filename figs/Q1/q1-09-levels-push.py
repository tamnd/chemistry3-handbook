"""Q1, Chapter 9, fig:nud-levels-push. Two levels before and after the coupling, with the clouds of the two new states."""

from _q1_09 import FULL, GAIN, GREY, INK, KINETIC, SQUARE, W, frame, level, line, math, np, page, psi, text, under, walls

from chb.figlib import figure

H = 3.0
D, B = 4.0, 1.4                                                    # units of the drawing: the coupling is large so that one sees the shift
UP, LOW = np.linalg.eigvalsh([[0, B], [B, D]])[::-1]
SHOW = 0.2
assert abs((UP - D) + LOW) < 1e-12 and 0.4 < -LOW < 0.46
N = 1 / math.sqrt(1 + SHOW * SHOW)


@figure("q1-09-levels-push", size=(FULL, H), kind="graph",
        alt="Left: two levels with the distance D, and beside them the two levels after the coupling. The lower one has gone down and the upper one has gone up by the same short distance. Right: two boxes with a floor that rises to the right. "
            "In the lower one the cloud of the new state 1 leans to the left, to the low side. In the upper one the two hills of the new state 2 differ, and the right one is higher.")
def push(c):
    page(c, FULL, H)
    y = lambda e: 1.75 + e * 0.95
    for e, words in ((0, "$E_1$"), (D, "$E_2$")):
        level(c, 0.95, 2.75, y(e), GREY, 2.0)
        text(c, 0.9, y(e), words, INK, "left", gap=2)
        c.segment((2.75, y(e)), (6.6, y(e)), color=GREY, width=0.7, dash="dotted")
    for e, col, base, pos in ((LOW, GAIN, 0, "below"), (UP, KINETIC, D, "above")):
        c.segment((2.75, y(base)), (4.0, y(e)), color=GREY, width=0.8, dash="dashed")
        level(c, 4.0, 5.8, y(e), col, 2.4)
        c.arrow((6.2, y(base)), (6.2, y(e)), color=col, width=1.3)
        text(c, 6.35, y((base + e) / 2), "$b^2/D$", INK, "right", gap=1)
    c.path([(1.85, y(0) + 0.05), (1.85, y(D) - 0.05)], color=INK, width=0.9, arrow="<->")
    text(c, 1.95, y(D / 2), "$D$", INK, "right", gap=1)
    text(c, 4.9, y(D / 2), "coupling $b$", INK)
    text(c, 1.85, 0.4, "before")
    text(c, 4.9, 0.4, "after")
    x0, x1 = 9.0, W - 0.7
    for y0, sign, words in ((0.85, 1, "leans to the low side"), (4.25, -1, "leans to the high side")):
        f = frame(c, (0, 1), (0, 2.7), (x0, y0 + 0.45, x1, y0 + 2.35))
        walls(c, x0, x1, y0, y0 + 2.45, floor=False)
        c.path([(x0, y0), (x1, y0), (x1, y0 + 0.45)], closed=True, color=KINETIC, width=0.8, fill="#F3D3DA")
        c.segment((x0, y0 + 0.45), (x1, y0 + 0.45), color=INK, width=0.5)
        old, other = (1, 2) if sign > 0 else (2, 1)
        g = lambda x, a=old, b=other, s=sign: (N * (psi(a, x) + s * SHOW * psi(b, x))) ** 2
        under(c, f, g, 0, 1, SQUARE, 0.78)
        line(c, f, lambda x, a=old: psi(a, x) ** 2, 0, 1, GREY, 1.1, "dashed")
        line(c, f, g, 0, 1, SQUARE, 1.7)
        text(c, (x0 + x1) / 2, y0 - 0.33, words)
    assert (N * (psi(2, 0.75) - SHOW * psi(1, 0.75))) ** 2 > (N * (psi(2, 0.25) - SHOW * psi(1, 0.25))) ** 2
