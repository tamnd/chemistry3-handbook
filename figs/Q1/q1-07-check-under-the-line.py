"""Q1, Chapter 7, fig:gue-under-the-line. For a check: three curves in a box and three bars, one of which no curve can have."""

from _q1_07 import FULL, INK, SQUARE, TOTAL, W, bar, energy, frame, math, page, parabola, signs, tent, text, walls

from chb.figlib import figure

H = 2.7
WAVY = lambda x: (math.sin(math.pi * x) + 0.3 * math.sin(5 * math.pi * x)) / 1.3
CURVES = (("A", tent), ("B", WAVY), ("C", parabola))
BARS = (("I", 1.01), ("II", 0.93), ("III", 1.22))
assert [round(energy(g), 2) for _, g in CURVES] == [1.22, 2.98, 1.01]


@figure("q1-07-check-under-the-line", size=(FULL, H), kind="graph",
        alt="Left: three boxes with the curves A, a tent, B, a hill with strong ripples, and C, a parabola. Right: three bars I, II and III with the heights 1.01, 0.93 and 1.22, and a line at 1.")
def check(c):
    page(c, FULL, H)
    for i, (name, g) in enumerate(CURVES):
        x = 0.4 + i * 2.55
        f = frame(c, (0, 1), (0, 1.1), (x, 1.6, x + 1.95, 5.2))
        signs(c, f, g, 0, 1)
        walls(c, x, x + 1.95, 1.6, 5.4)
        text(c, x + 0.98, 1.05, name, INK)
    b = frame(c, (0, 3), (0, 1.5), (9.2, 1.6, W - 0.35, 5.2))
    b.axes("", "E/E_1", xticks=[], yticks=[0, 0.5, 1, 1.5], over=0.2)
    for i, (name, e) in enumerate(BARS):
        bar(c, b(i + 0.55, 0)[0], b(0, 0)[1], b(0, e)[1], 0.75, SQUARE)
        text(c, b(i + 0.55, 0)[0], 1.05, name, INK)
        text(c, *b(i + 0.55, e if e > 1 else e - 0.22), f"{e:.2f}", INK, "above" if e > 1 else "center", gap=3 if e > 1 else 0)
    c.segment(b(0, 1), b(3.05, 1), color=TOTAL, width=1.3)
