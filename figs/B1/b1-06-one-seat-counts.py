"""B1, Chapter 6, fig:hbn-one-seat-counts. Twelve molecules with one seat at a half, one and two times the half pressure."""

from _b1 import page, tint
from _b1_06 import BRIGHT, STORE, words
from chb.figlib import FULL, figure

H = 2.05
PANELS = ((4, "half as much", (1, 4, 6, 11)), (6, "the half pressure", (0, 3, 5, 6, 8, 10)), (8, "two times as much", (0, 1, 3, 4, 6, 7, 9, 10)))
FREE = ((1.09, 1.27), (2.83, 2.42), (1.96, 2.44), (3.7, 1.28), (0.22, 2.4), (2.8, 1.24), (1.12, 3.56), (3.68, 3.57))   # between the molecules
for _n, _, _taken in PANELS:
    assert len(_taken) == _n
for _k, (_n, _, _) in enumerate(PANELS):
    assert abs(_n / 12 - (1 / 3, 1 / 2, 2 / 3)[_k]) < 1e-9


@figure("b1-06-one-seat-counts", size=(FULL, H), kind="particles",
        alt="Three boxes with twelve molecules each. A molecule is a round body with one notch for a guest. In the left box four of the twelve notches hold a red guest, in the middle box six, in the right box eight. Free guests fly between the molecules, two on the left, four in the middle and eight on the right.")
def f(c):
    page(c, FULL, H)
    for k, (n, name, taken) in enumerate(PANELS):
        x0, y0, w, h = 0.3 + 4.4 * k, 1.05, 3.9, 3.75
        c.rounded_rect(x0, y0, x0 + w, y0 + h, 0.12, color="muted", width=0.9)
        for i in range(12):
            x, y = x0 + 0.65 + 0.87 * (i % 4), y0 + 0.62 + 1.2 * (i // 4)
            c.circle((x, y), 0.32, fill=tint(STORE, 0.7), color=STORE, width=1.0)
            c.circle((x + 0.2, y + 0.2), 0.14, fill=BRIGHT if i in taken else "white", color=BRIGHT if i in taken else STORE, width=0.8)
        for u, v in FREE[:2 ** (k + 1)]:
            assert all((u - 0.65 - 0.87 * a) ** 2 + (v - 0.62 - 1.2 * b) ** 2 > 0.45 ** 2 for a in range(4) for b in range(3))
            c.circle((x0 + u, y0 + v), 0.09, fill=BRIGHT, color=None)
        words(c, (x0 + w / 2, 0.68), f"{name}", "center", "ink")
        words(c, (x0 + w / 2, 0.25), f"{n} of 12 taken", "center", STORE)
