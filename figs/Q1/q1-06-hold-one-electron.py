"""Q1, Chapter 6, fig:spi-hold-one-electron, the still picture of interactive/hold-one-electron: three places of the first electron."""

from _q1_06 import FULL, INK, SQUARE, base, density, frame, held, page, second, text

from chb.figlib import figure

H = 2.2
PLACES = (0.15, 0.4, 0.8)
TOP = max(second(k, p)(x / 200) for k in (1, -1) for p in PLACES for x in range(201))
assert TOP < 3.6 and all(second(-1, p)(p) < 1e-20 for p in PLACES)


@figure("q1-06-hold-one-electron", size=(FULL, H), kind="graph",
        alt="Three boxes. The first electron is held at 0.15, at 0.4 and at 0.8 of the length. Each time the full curve of the minus kind is zero there, and the broken curve of the plus kind is not.")
def hold(c):
    page(c, FULL, H)
    for i, p in enumerate(PLACES):
        x = 0.55 + 4.4 * i
        f = frame(c, (0, 1), (0, 3.6), (x, 1.0, x + 3.6, 4.6))
        base(c, f, (0, 1), words="")
        density(c, f, second(1, p), SQUARE, "dashed", 1.4)
        density(c, f, second(-1, p), SQUARE, "solid", 2.0)
        held(c, f, p, 3.45, f"${p:g}L$")
    text(c, 6.9, 0.1, "full line: minus kind,\\quad broken line: plus kind", INK, "above", gap=0)
