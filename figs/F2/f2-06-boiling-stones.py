"""F2, Chapter 6, fig:bat-boiling-stones. Where a bubble can begin: smooth glass, a new stone, a stone that was used once."""

from _f2_06 import HOT, WARM, tint

from chb.figlib import FULL, figure

STONE = "#9A9186"


def stone(c, full):
    c.path([(-2.6, 0.05), (-2.9, 0.9), (-2.3, 1.9), (-1.2, 2.3), (0.1, 2.2), (1.4, 2.5), (2.5, 1.7), (2.8, 0.8), (2.4, 0.05)], closed=True, smooth=False, fill=tint(STONE, 0.25), width=0.9)
    for p in (((-1.75, 2.12), (-1.5, 0.9), (-1.05, 0.8), (-1.0, 2.3)), ((0.55, 2.3), (0.75, 1.0), (1.15, 0.95), (1.25, 2.47)), ((-0.5, 2.24), (-0.4, 1.5), (-0.1, 1.45), (0.0, 2.2))):
        c.path(list(p), closed=True, fill=tint(WARM, 0.6) if full else "white", width=0.8)


@figure("f2-06-boiling-stones", size=(FULL, 2.5), panels=3, kind="drawing",
        alt="The ground of a hot flask three times, much larger than real. On smooth glass there is no bubble, and the liquid gets hotter than its boiling point. On a new stone there is air in the "
            "pores, and a chain of bubbles rises from each. In a stone that was used before, the pores are full of liquid, and no bubble starts.")
def stones(a, b, d):
    for c, cap in ((a, "smooth glass"), (b, "a new stone"), (d, "the same stone, second time")):
        c.view(-5.6, 5.6, -1.4, 9.0)
        c.caption = cap
        c.path([(-5, 0), (5, 0), (5, 7.6), (-5, 7.6)], closed=True, color=None, fill=tint(WARM, 0.62))
        c.segment((-5, 7.6), (5, 7.6), color=WARM, width=0.8)
        c.rounded_rect(-5, -0.45, 5, 0, 0.05, fill="white", width=0.9)
    stone(b, False)
    stone(d, True)
    for x, off in ((-1.35, 0.0), (0.95, 0.6), (-0.2, 1.2)):
        for k in range(4):
            r = 0.2 + 0.1 * k
            b.circle((x + (0.15 if k % 2 else -0.1), 2.8 + off * 0.5 + 1.2 * k), r, fill="white", width=0.8)
    a.text((0, 4.0), "too hot, and", gap=0, size="small", color=HOT)
    a.text((0, 3.1), "still no bubble", gap=0, size="small", color=HOT)
    b.text((-4.2, 4.6), "air", gap=0, size="small")
    b.segment((-3.8, 4.2), (-1.5, 1.7), width=0.6)
    d.text((0, 5.2), "no air left", gap=0, size="small", color=HOT)
    d.segment((0, 4.8), (0.9, 2.0), width=0.6)
