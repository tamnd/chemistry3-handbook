"""M3, Chapter 1, The opening. One phone and four answers to the floor."""

# names
import math

from _m3 import GREY, LINE, METAL, POLYMER, page, rect, says, words
from _m3_01 import SCREEN, slab, star, turned

from chb.figlib import FILL, FULL, MAIN, MARK, figure, tint
# end

H = 2.75


@figure("m3-01-opening-four-answers", size=(FULL, H), kind="drawing",
        alt="A phone stands on its lower left corner on a stone floor. A star of cracks begins at this corner of the glass, the grey frame has a small dent there, a green cover is pulled half off and is whole, and waves of sound come from the top.")
def draw(c):
    page(c, FULL, H)
    rect(c, 0.2, 0.35, 13.4, 0.75, colour=None, width=0, fill="#D6D3D1")
    c.segment((0.2, 0.75), (13.4, 0.75), color=LINE, width=1.4)
    p = turned(4.5, 0.86, 14)
    L, B = 6.0, 3.1
    body = [(x, y) for x, y in slab(L, B, 0.42) if not (x < 0.6 and y < 0.6)]
    k = min(range(len(body)), key=lambda i: math.dist(body[i], (0, 0.46)) if body[i][0] < 0.1 else 99)
    dent = [(0.0, 0.62), (0.13, 0.42), (0.16, 0.3), (0.3, 0.17), (0.42, 0.13), (0.62, 0.0)]
    body = body[:k + 1] + dent + body[k + 1:]
    c.path([p(x, y) for x, y in body], closed=True, color=LINE, width=1.4, fill=tint(METAL, 0.45), layer=FILL)
    glass = [p(0.2 + x, 0.2 + y) for x, y in slab(L - 0.4, B - 0.4, 0.28)]
    c.path(glass, closed=True, color=LINE, width=0.9, fill=SCREEN, layer=FILL)
    for pts in star(0.27, 0.27, 2.3, seed=11, rays=10, a0=-2, a1=92):
        c.path([p(max(x, 0.22), max(y, 0.22)) for x, y in pts], color="#111827", width=0.8, layer=MAIN)
    q = turned(5.9, 0.98, 14)
    cover = [(2.5, -0.13), (4.75, -0.13), (4.98, 0.1), (4.98, 2.98), (4.75, 3.21), (2.5, 3.21)]
    c.path([q(x, y) for x, y in cover], color=POLYMER, width=4.2, layer=MAIN)
    for r in (0.55, 0.85, 1.15):
        x, y = p(L - 1.2, B / 2)
        c.arc((x, y), r, -25, 53, color="#1D4ED8", width=1.3, layer=MAIN)
        c.arc((x, y), r, 155, 233, color="#1D4ED8", width=1.3, layer=MAIN)
    c.circle(p(L - 1.2, B / 2), 0.16, fill="#1D4ED8", color="#1D4ED8", width=0.5)
    for x, y, head, what, end in ((0.3, 5.0, r"\textbf{the glass}", "a star of cracks", p(1.1, 1.75)), (0.3, 2.5, r"\textbf{the frame}", "a dent that stays", p(0.04, 0.35)),
                                  (11.35, 1.75, r"\textbf{the cover}", "as before", q(5.05, 0.75)), (11.35, 5.9, r"\textbf{the inside}", "it still rings", p(L - 0.55, B - 1.0))):
        words(c, x, y, [head, what], pos="right", gap=0)
        left = x < 5
        a = (x + 2.75, y) if left else (x - 0.1, y)
        c.segment(a, end, color=GREY, width=0.8, layer=MARK)
    words(c, 12.2, 0.16, "", gap=0)
    says(c, 13.35, 0.12, "drawn, an invented phone")
