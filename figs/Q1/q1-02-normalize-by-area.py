"""Q1, Chapter 2, fig:box-normalize-by-area. The square of the first function before and after it gets its height: the area goes from L/2 to 1."""

from _q1_02 import FULL, INK, PLUS, SQUARE, frame, math, page, text, under

from chb.figlib import figure

H = 2.5
L = 0.8                                                          # nm, a box in which both areas can be seen
FACTOR = math.sqrt(2 / L)
assert round(FACTOR, 2) == 1.58


@figure("q1-02-normalize-by-area", size=(FULL, H), kind="graph",
        alt="Two graphs over a box of 0.8 nanometres. Left: the sine reaches 1, and the filled area under its square is 0.4. Right: the function is 1.58 times as high, and the area under its square, which "
            "reaches 2.5, is 1.")
def area_one(c):
    page(c, FULL, H)
    for x0, k, words, size in ((0.75, 1.0, "before", "0.4"), (7.15, FACTOR, "after", "1")):
        f = frame(c, (0, L), (0, 2.7), (x0, 0.95, x0 + 4.65, 5.2))
        f.axes("x", "", r"\mathrm{nm}", "", xticks=(0, 0.4, 0.8), yticks=(0, 1, 2), over=0.25)
        g = lambda x: k * math.sin(math.pi * x / L)
        under(c, f, lambda x: g(x) ** 2, 0, L)
        f.curve(lambda x: g(x) ** 2, 0, L, color=SQUARE, width=1.8)
        f.curve(g, 0, L, color=PLUS, width=1.6)
        text(c, x0 + 2.45, 5.75, words, INK, size="normalsize")
        text(c, *f(L / 2, 0.42), f"area {size}", SQUARE)
        text(c, *f(0.60 if k == 1 else 0.63, 0.98 if k == 1 else 1.3), r"$\psi$", PLUS, "right", gap=3)
        text(c, *f(0.52 if k > 1 else 0.2, 2.1 if k > 1 else 0.25), r"$\psi^2$", SQUARE, "right" if k > 1 else "center", gap=4)
