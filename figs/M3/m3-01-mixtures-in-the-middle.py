"""M3, Chapter 1, Section 5. Three composites and the work of their parts."""

# names
import math

from _m3 import CERAMIC, COMPOSITE, LINE, POLYMER, line, page, rect, says, words
from _m3_01 import slab

from chb.figlib import BACK, FILL, FULL, MAIN, MARK, figure, tint
# end

H = 2.75


@figure("m3-01-mixtures-in-the-middle", size=(FULL, H), kind="drawing",
        alt="Three windows. A circuit board with a cloth of glass threads in a resin, bone with fibres and small mineral pieces between them, and wood as a bundle of tubes. Under each stands what the two parts do.")
def draw(c):
    page(c, FULL, H)
    s, W, h, y0 = 13.4 / 3, 3.9, 2.5, 3.55
    for k, (name, one, two) in enumerate((("board under the chips", ["glass threads:", "stiff, carry the pull"], ["resin: gives the shape,", "holds the threads"]),
                                          ("bone", ["mineral:", "makes it stiff"], ["protein: keeps it", "from cracking"]), ("wood", ["cellulose fibres:", "carry the pull"], ["glue between them:", "holds the bundle"]))):
        x0 = 0.1 + s * k + (s - W) / 2
        words(c, x0 + W / 2, y0 + h + 0.32, rf"\textbf{{{name}}}")
        words(c, x0 + W / 2, 2.85, one, colour=CERAMIC if k < 2 else POLYMER, line=0.38)
        words(c, x0 + W / 2, 1.75, two, colour=POLYMER if k < 2 else COMPOSITE, line=0.38)
        if k == 0:
            rect(c, x0, y0, x0 + W, y0 + h, colour=None, width=0, fill=tint(POLYMER, 0.75), layer=BACK)
            for j in range(4):
                for i in range(6):
                    x, y = x0 + 0.32 + 0.65 * i, y0 + 0.31 + 0.625 * j
                    first, last = (0.2, 0.26), (0.325, 0.2)
                    for over in ((0, 1) if (i + j) % 2 else (1, 0)):
                        a, b = ((0.325, 0.18) if over else (0.18, 0.3125))
                        rect(c, x - a, y - b, x + a, y + b, colour=CERAMIC, width=0.6, fill=tint(CERAMIC, 0.82 if over else 0.7), layer=MAIN)
                        for t in (-0.09, 0, 0.09):
                            c.segment((x - a, y + t) if over else (x + t, y - b), (x + a, y + t) if over else (x + t, y + b), color=CERAMIC, width=0.4)
        elif k == 1:
            rect(c, x0, y0, x0 + W, y0 + h, colour=None, width=0, fill="#FBF3E4", layer=BACK)
            for j in range(7):
                y = y0 + 0.2 + 0.35 * j
                c.path([(x0 + W * i / 40, y + 0.03 * math.sin(0.5 * i + j)) for i in range(41)], color=POLYMER, width=3.0, layer=FILL)
                for i in range(7):
                    x = x0 + 0.05 + 0.6 * i + (0.3 if j % 2 else 0)
                    if x + 0.36 < x0 + W and j < 6:
                        rect(c, x, y + 0.11, x + 0.36, y + 0.24, colour=CERAMIC, width=0.5, fill=tint(CERAMIC, 0.45), layer=MAIN)
        else:
            rect(c, x0, y0, x0 + W, y0 + h, colour=None, width=0, fill=tint(COMPOSITE, 0.75), layer=BACK)
            w = W / 7
            for j in range(4):
                for i in range(7):
                    x, y = x0 + w * i, y0 + h / 4 * j
                    c.path([(x + 0.04 + u, y + 0.04 + v) for u, v in slab(w - 0.08, h / 4 - 0.08, 0.14)], closed=True, color=POLYMER, width=1.0, fill=tint(POLYMER, 0.65), layer=FILL)
                    c.path([(x + 0.14 + u, y + 0.14 + v) for u, v in slab(w - 0.28, h / 4 - 0.28, 0.09)], closed=True, color=POLYMER, width=0.6, fill="#ffffff", layer=MAIN)
        rect(c, x0, y0, x0 + W, y0 + h, colour=LINE, width=1.2, layer=MARK)
    words(c, 0.3, 0.75, "above the part that carries the load, below the part that holds it", pos="right", gap=0, colour="mutedtext")
    says(c, 13.35, 0.3, "drawn, three different scales")
