"""Q1, Chapter 2, fig:box-two-in-each-level. Six electrons in the box of the first dye and twelve in the box of the last one, on one scale of energy."""

from _q1_02 import INK, KINETIC, MOST, TOTAL, frame, hard, level, page, text, upright

from chb.figlib import figure

H = 3.3
A, B = 6 * 0.139, 12 * 0.139
JUMP = [level(n // 2 + 1, x) - level(n // 2, x) for n, x in ((6, A), (12, B))]
assert [round(j, 2) for j in JUMP] == [3.78, 1.76]


@figure("q1-02-two-in-each-level", size=(MOST, H), kind="graph",
        alt="Two boxes on one energy axis. The left one is 0.83 nanometres long. Its three lowest levels hold two electrons each, and an arrow of 3.78 electronvolts goes to the empty fourth level. The right one is "
            "1.67 nanometres long. Six levels hold two electrons each, and the arrow to the seventh is 1.76 electronvolts long.")
def filled(c):
    page(c, MOST, H)
    f = frame(c, (0, 10), (0, 9.4), (1.1, 0.95, 11.9, 7.5))
    upright(c, f, (0, 2, 4, 6, 8), grid=False)
    for x, w, length, n, jump in ((1.9, 2.4, A, 6, JUMP[0]), (6.6, 4.8 * 0.72, B, 12, JUMP[1])):
        hard(c, x, x + w, f(0, 0)[1], f(0, 9.4)[1], w=0.22)
        for j in range(1, n // 2 + 2):
            y = f(0, level(j, length))[1]
            empty = j > n // 2
            c.segment((x, y), (x + w, y), color=TOTAL, width=0.9 if empty else 1.5, dash="dashed" if empty else "solid")
            if not empty:
                for d in (-0.11, 0.11):
                    c.circle((x + 0.3 * w + d * 1.4, y), 0.1, n=30, color=TOTAL, fill=TOTAL)
            text(c, x + w + 0.25, y, str(j), INK, "right", gap=1) if j > 1 or n == 6 else None
        y0, y1 = f(0, level(n // 2, length))[1], f(0, level(n // 2 + 1, length))[1]
        c.arrow((x + 0.55 * w, y0), (x + 0.55 * w, y1), color=KINETIC, width=1.4)
        text(c, x + 0.55 * w, (y0 + y1) / 2, f"{jump:.2f} eV", KINETIC, "right", gap=3)
        text(c, x + w / 2, 0.45, f"{length:.2f} nm, {n} electrons", INK)
