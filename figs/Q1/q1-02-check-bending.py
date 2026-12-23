"""Q1, Chapter 2, fig:box-check-bending. Three pieces of wave functions: the first and the third turn toward the axis, the second turns away."""

from _q1_02 import BACK, FULL, GREY, INK, PLUS, math, np, page, text

from chb.figlib import figure

H = 1.75
PIECES = {1: lambda u: 1.45 * math.sin(0.75 + 1.7 * u), 2: lambda u: 0.42 * math.cosh(2.3 * (u - 0.35)), 3: lambda u: -1.35 * math.sin(0.35 + 1.9 * u)}
for number, piece in PIECES.items():                          # the bend against the height
    signs = {math.copysign(1, (piece(u + 0.01) - 2 * piece(u) + piece(u - 0.01)) * piece(u)) for u in np.linspace(0, 1, 21)}
    assert signs == ({1.0} if number == 2 else {-1.0})


@figure("q1-02-check-bending", size=(FULL, H), kind="graph",
        alt="Three short pieces of curves with a horizontal axis. The first lies above the axis and is a hill. The second lies above the axis and is a valley. The third lies below the axis and is a "
            "valley.")
def pieces(c):
    page(c, FULL, H)
    for i, (number, piece) in enumerate(PIECES.items()):
        x0, base = 0.5 + 4.45 * i, (1.35, 1.35, 2.95)[i]
        c.path([(x0, base), (x0 + 3.6, base)], color=GREY, width=0.8, layer=BACK)
        c.path([(x0 + 0.3 + 3.0 * u, base + 1.15 * piece(u)) for u in np.linspace(0, 1, 100)], color=PLUS, width=2.2)
        text(c, x0 + 1.8, 3.75, str(number), INK, size="normalsize")
        text(c, x0 + 3.6, base, "axis", GREY, "below" if number < 3 else "above", gap=3)
