"""Q1, Chapter 2, fig:box-levels-hard-and-soft. The levels of a box of 1 nm with hard walls and with walls of 5 eV."""

from _q1_02 import FILL, INK, MOST, POTENTIAL, SOFT, TOTAL, WALL, block, frame, hard, level, page, text, tint, upright

from chb.figlib import figure

H = 3.3
TOP = 6.6


@figure("q1-02-levels-hard-and-soft", size=(MOST, H), kind="graph",
        alt="Two wells on one energy axis. Left, hard walls, with levels at 0.38, 1.50, 3.38 and 6.02 electronvolts. Right, walls that end at 5 electronvolts, with levels at 0.27, 1.08, 2.38 and 4.06. Above 5 the right side is "
            "one grey band: every energy is allowed. Dashed lines join the levels with the same number.")
def two(c):
    page(c, MOST, H)
    f = frame(c, (0, 10), (0, TOP), (1.1, 0.85, 11.9, 7.4))
    upright(c, f, range(7), grid=False)
    a, b, p, q, w = 2.0, 4.9, 7.7, 10.6, 1.0
    top, five, zero = f(0, TOP)[1], f(0, 5)[1], f(0, 0)[1]
    hard(c, a, b, zero, top, w=0.3)
    block(c, p - w, zero, p, five)
    block(c, q, zero, q + w, five)
    c.path([(p - w, five), (p, five), (p, zero), (q, zero), (q, five), (q + w, five)], color=POTENTIAL, width=1.6)
    c.path([(p - w, five), (q + w, five), (q + w, top), (p - w, top)], closed=True, color=None, fill=tint(TOTAL, 0.86), layer=FILL)
    text(c, (p + q) / 2, (five + top) / 2, "every energy", INK)
    for j, e in enumerate(SOFT, 1):
        y, z = f(0, level(j))[1], f(0, e)[1]
        c.segment((a, y), (b, y), color=TOTAL, width=1.7)
        c.segment((p, z), (q, z), color=TOTAL, width=1.7)
        c.segment((b + 0.35, y), (p - w - 0.05, z), color=WALL, width=0.7, dash="dashed")
        text(c, (a + b) / 2, y, f"{level(j):.2f} eV", INK, "above", gap=2)
        text(c, (p + q) / 2, z, f"{e:.2f} eV", INK, "above", gap=2)
    text(c, (a + b) / 2, 0.4, "hard walls", INK)
    text(c, (p + q) / 2, 0.4, "walls of 5 eV", INK)
