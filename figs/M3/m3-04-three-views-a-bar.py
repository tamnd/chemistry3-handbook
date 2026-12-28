"""M3, Chapter 4, opening. One bar as the eye sees it, as rows of atoms and as an equation."""

# names
from _m3 import GREY, METAL, PULL, page, words
from _m3_04 import flat_bar, kind, pulls

from chb.figlib import FULL, MARK, figure, tint
# end

H = 2.5


@figure("m3-04-three-views-a-bar", size=(FULL, H), aspect="auto", kind="three-views",
        alt="Three columns. What you see: a bar of 50 millimetres that a pull makes longer by 0.05 millimetres. What the particles do: rows of atoms whose gaps along the pull open a little, and a lens shows the springs between them. What you write: stress is force over area, strain is stretch over length, stress is the modulus times the strain.")
def views(c):
    page(c, FULL, H)
    s = 2.54 * FULL / 3
    for k, head in enumerate(("What you see", "What the particles do", "What you write")):
        words(c, s * (k + 0.5), 5.95, rf"\textbf{{{head}}}")
        if k:
            c.segment((s * k, 0.3), (s * k, 5.65), color="light", width=0.8)
    flat_bar(c, 1.5, 1.5, 4.6, 0.7)
    flat_bar(c, 3.1, 1.5, 4.72, 0.68)
    pulls(c, 3.1, 1.5, 4.72)
    c.segment((1.0, 4.6), (3.75, 4.6), color="mutedtext", width=0.8, dash="dashed")
    words(c, 1.5, 1.2, "50 mm")
    words(c, 1.5, 0.5, "before", colour="mutedtext")
    words(c, 3.1, 0.5, "50.05 mm", colour="mutedtext")
    x0, y0 = s + 0.95, 1.55
    for side, x in enumerate((x0, x0 + 1.75)):
        d = 0.5 if side == 0 else 0.56
        for i in range(3):
            for j in range(6):
                if j < 5:
                    c.segment((x + 0.45 * i, y0 + d * j), (x + 0.45 * i, y0 + d * (j + 1)), color=PULL if side else GREY, width=1.1)
                c.circle((x + 0.45 * i, y0 + d * j), 0.16, fill=tint(METAL, 0.45), color=METAL, width=0.8, layer=MARK)
        if side:
            pulls(c, x + 0.45, y0 - 0.2, y0 + 5 * d + 0.2)
    words(c, s * 1.5, 0.5, "each gap opens a little", colour="mutedtext")
    for y, t in ((4.75, r"$\sigma = \dfrac{F}{A}$"), (3.3, r"$\varepsilon = \dfrac{\Delta L}{L}$"), (1.95, r"$\sigma = E\,\varepsilon$")):
        words(c, 2.5 * s, y, t)
    words(c, 2.5 * s, 0.5, "for this material, any size", colour="mutedtext")
