"""Q1, Chapter 2, fig:box-box-functions-1-to-4. The first four functions of a box of 1 nm on their levels, with the nodes as dots."""

from _q1_02 import FULL, INK, TOTAL, WIDE, frame, hard, level, math, np, page, text, upright, wave

from chb.figlib import figure

H = 3.4


@figure("q1-02-box-functions-1-to-4", size=(WIDE, H), kind="graph",
        alt="A box of 1 nanometre with hard walls. Four lines at 0.376, 1.504, 3.384 and 6.016 electronvolts carry four waves with one, two, three and four hills or valleys. The nodes "
            "inside are dots: none, one, two and three.")
def functions(c):
    page(c, WIDE, H)
    f = frame(c, (0, 1), (0, 7), (2.3, 0.95, 7.6, 7.75))
    upright(c, f, (0, 2, 4, 6), grid=False, at=-0.16)
    hard(c, f(0, 0)[0], f(1, 0)[0], f(0, 0)[1], f(0, 7)[1])
    for j in (1, 2, 3, 4):
        base = f(0, level(j))[1]
        c.segment(f(0, level(j)), f(1, level(j)), color=TOTAL, width=0.6)
        high = 0.36 if j == 1 else 0.55
        wave(c, [(f(x, 0)[0], base + high * math.sin(j * math.pi * x)) for x in np.linspace(0, 1, 301)], base)
        for k in range(1, j):
            c.circle((f(k / j, 0)[0], base), 0.075, n=30, color=INK, fill=INK)
        text(c, f(1, 0)[0] + 0.45, base, rf"$j = {j}$", INK, "right", gap=1)
        text(c, f(1, 0)[0] + 1.6, base, f"{level(j):.2f} eV", INK, "right", gap=1)
    for x in (0, 1):
        text(c, *f(x, 0), str(x), INK, "below", gap=4)
    text(c, *f(0.5, 0), "place in nm", INK, "below", gap=4)
    assert FULL
