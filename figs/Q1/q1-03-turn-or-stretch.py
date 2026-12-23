"""Q1, Chapter 3, fig:ope-turn-or-stretch. The operator of the energy of motion on levels 1 and 2 of a box of 1 nm, on their sum, and on a parabola."""

from _q1_03 import E1, E2, FULL, HBAR2, INK, RIGHT, WRONG, graph, hard, line, math, page, text, wave

from chb.figlib import figure

H = 2.35
S = lambda j: lambda u: math.sin(j * math.pi * u)
CASES = (("level 1", S(1), lambda u: E1 * S(1)(u), r"$0.376\times$ the same", True),
         ("level 2", S(2), lambda u: E2 * S(2)(u), r"$1.504\times$ the same", True),
         ("their sum", lambda u: S(1)(u) + S(2)(u), lambda u: E1 * S(1)(u) + E2 * S(2)(u), "another shape", False),
         ("a parabola", lambda u: 4 * u * (1 - u), lambda u: 8 * HBAR2, "another shape", False))
assert round(2 * HBAR2, 4) == 0.0762


@figure("q1-03-turn-or-stretch", size=(FULL, H), kind="graph",
        alt="Four boxes in an upper row and four in a lower row. Level 1, one hill, comes out as a lower hill of the same shape. Level 2, a hill and a valley, comes out higher and with the same shape. The sum of both comes "
            "out with a much larger valley. A parabola comes out as a flat line.")
def four(c):
    page(c, FULL, H)
    for i, (name, f, g, words, good) in enumerate(CASES):
        x0 = 0.35 + 3.36 * i
        x1 = x0 + 2.6
        for y, h, scale in ((4.35, f, 0.52), (1.65, g, 0.52)):
            hard(c, x0, x1, y - 0.95, y + 0.95, w=0.12)
            line(c, x0, x1, y)
            wave(c, graph(h, x0, x1, y, scale), y)
        c.arrow(((x0 + x1) / 2, 3.33), ((x0 + x1) / 2, 2.68), color=INK, width=1.0)
        text(c, (x0 + x1) / 2 + 0.12, 3.02, r"$\hat T$", INK, "right", gap=1)
        text(c, (x0 + x1) / 2, 5.62, name, INK)
        text(c, (x0 + x1) / 2 + 0.16, 0.3, words, RIGHT if good else WRONG)
