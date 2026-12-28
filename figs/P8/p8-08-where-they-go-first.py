"""P8, Chapter 8: little, more and much soap in water, seen at the surface and below it."""

from _p8_08 import FULL, cut, figure, page, panel, pool, singles, surface, words


@figure("p8-08-where-they-go-first", size=(FULL, 2.95), kind="particles",
        alt="Three panels of water with its surface. Little soap: three molecules at the surface with the tails in the air and one single "
            "in the water. More soap: ten at the surface side by side and three single below. Still more: the surface has the same ten, "
            "there are three singles as before, and two balls have formed in the water.")
def first(c):
    page(c, FULL, 2.95)
    singles_at = [(1.0, 1.7, 60), (2.6, 3.3, 150), (3.35, 1.6, 30)]
    for k, (t, w) in enumerate((("little", "nearly all are at the surface"), ("more", "the surface is nearly full"), ("still more", "balls take the rest"))):
        x = 0.15 + 4.45 * k
        panel(c, x, 0.8, x + 4.25, 7.3, t)
        pool(c, x + 0.05, 0.9, x + 4.2, 5.2)
        surface(c, x + 0.15, x + 4.1, 5.2, 3 if k == 0 else 10, length=1.05, r=0.15, lean=30 if k == 0 else 6)
        words(c, x + 2.12, 0.38, w)
        if k < 2:
            singles(c, [(x + a, y, d) for a, y, d in (singles_at if k else [(2.4, 2.6, 40)])], length=0.7, r=0.12)
        else:
            cut(c, (x + 1.25, 3.45), 14, length=0.72, r=0.12, core=0.06)
            cut(c, (x + 3.1, 2.1), 14, length=0.72, r=0.12, core=0.06, start=77)
            singles(c, [(x + 0.55, 1.45, 30), (x + 3.0, 4.05, 200), (x + 3.7, 3.55, 80)], length=0.6, r=0.12)
