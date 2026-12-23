"""Q1, Chapter 7, fig:gue-element-area. The product of the states 1 and 2, and its area over the raised half of the box."""

from _q1_07 import FULL, GREY, INK, MINUS, PLUS, WALL, BACK, frame, math, np, page, psi, signs, text, tint

from chb.figlib import figure

H = 2.7
PRODUCT = lambda x: psi(1, x) * psi(2, x)
XS = np.linspace(0.5, 1, 40001)
HALF = float(np.trapezoid([PRODUCT(x) for x in XS], XS))
assert round(HALF, 3) == -0.424 and abs(HALF + 4 / (3 * math.pi)) < 1e-6


@figure("q1-07-element-is-an-area", size=(FULL, H), kind="graph",
        alt="Left: state 1, a hill, and state 2, a hill on the left and a valley on the right. Right: their product. It is positive in the left half with the area 0.424 and negative in the right half, which is shaded, with "
            "the area minus 0.424.")
def element(c):
    page(c, FULL, H)
    f = frame(c, (0, 1), (-1.6, 1.6), (0.9, 0.9, 5.9, 5.9))
    f.axes("x", "", xticks=[0, 0.5, 1], yticks=[-1, 0, 1], over=0.15, xat=0, xticklabels=["", "", ""])
    signs(c, f, lambda x: psi(1, x), 0, 1, fill=False)
    signs(c, f, lambda x: psi(2, x), 0, 1, fill=False)
    text(c, *f(0.62, 1.4), r"$\psi_1$", PLUS, "right", gap=5)
    text(c, *f(0.86, -1.28), r"$\psi_2$", MINUS, "right", gap=4)
    g = frame(c, (0, 1), (-1.8, 1.8), (7.6, 0.9, 12.6, 5.9))
    a, b = g(0.5, -1.8), g(1, 1.8)
    c.path([a, (b[0], a[1]), b, (a[0], b[1])], closed=True, color=None, fill=tint(WALL, 0.86), layer=BACK)
    g.axes("x", r"\psi_1\psi_2", xticks=[0, 0.5, 1], yticks=[-1, 0, 1], over=0.15, xat=0, xticklabels=["", "", ""], grid=False)
    signs(c, g, PRODUCT, 0, 1, k=0.6)
    text(c, *g(0.27, 0.5), "$+0.424$", INK)
    text(c, *g(0.74, -0.5), "$-0.424$", INK)
    text(c, *g(0.75, 1.3), "the step", INK)
    text(c, *g(0.75, 0.95), "counts here", INK)
    text(c, 3.4, 0.35, "two functions", INK)
    text(c, 10.1, 0.35, "their product", INK)
