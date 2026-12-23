"""Q1, Chapter 3, fig:ope-parabola-in-parts. The parabola beside level 1, their difference fifty times larger, and the chances of levels 1, 3 and 5."""

from _q1_03 import GREY, INK, MINUS, PLUS, SQUARE, W95, frame, math, page, psi, text, tint

from chb.figlib import figure

H = 2.4
P = lambda x: math.sqrt(30) * x * (1 - x)
C = {j: 8 * math.sqrt(15) / (j * math.pi) ** 3 for j in (1, 3, 5)}
assert [f"{C[j] ** 2:.5f}" for j in (1, 3, 5)] == ["0.99856", "0.00137", "0.00006"]


@figure("q1-03-parabola-in-parts", size=(W95, H), kind="graph",
        alt="Left: over a box, a full curve and a dashed curve lie on each other as one hill, and a third thin curve, the difference times fifty, goes up and down around the axis. Right: three bars on a scale in powers of ten. "
            "The bar of level 1 reaches nearly to one, that of level 3 to 0.0014 and that of level 5 to 0.00006.")
def parts(c):
    page(c, W95, H)
    f = frame(c, (0, 1), (-2.4, 3.05), (0.8, 0.9, 6.3, 5.25))
    f.axes("x/L", "", "", "", xticks=(0, 0.5, 1), xticklabels=[""] * 3, yticks=(-2, -1, 0, 1, 2, 3), over=0.12)
    f.curve(P, 0, 1, color=PLUS, width=2.0)
    f.curve(lambda x: psi(1, x), 0, 1, color=INK, width=1.1, dash="dashed")
    f.curve(lambda x: 50 * (P(x) - psi(1, x)), 0, 1, color=MINUS, width=1.4)
    text(c, 3.55, 5.65, "parabola (full) and level 1 (dashed)", PLUS)
    text(c, 3.55, 0.42, r"difference $\times$ 50", MINUS)
    h = frame(c, (0, 3), (-5, 0), (8.2, 1.35, 12.3, 5.0))
    h.axes("", "", "", "", xticks=(), yticks=(-5, -4, -3, -2, -1, 0), yticklabels=["0.00001", "0.0001", "0.001", "0.01", "0.1", "1"], over=0)
    for k in range(-4, 1):
        c.segment(h(0, k), h(3, k), color=tint(GREY, 0.6), width=0.5)
    for i, j in enumerate((1, 3, 5)):
        y = math.log10(C[j] ** 2)
        c.path([h(i + 0.25, -5), h(i + 0.75, -5), h(i + 0.75, y), h(i + 0.25, y)], closed=True, color=SQUARE, fill=tint(SQUARE, 0.7), width=1.0)
        text(c, h(i + 0.5, 0)[0], 0.95, f"level {j}", INK)
        if i:
            text(c, *(h(i + 0.5, y) + (0, 0.25)), ("", "0.00137", "0.00006")[i], SQUARE)
    text(c, 10.25, 5.5, "chance, in powers of ten", SQUARE)
