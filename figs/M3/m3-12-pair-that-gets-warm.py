"""M3, Chapter 12, section 3. Two pairs after 40 K."""

# names
from _m3 import CERAMIC, METAL, POLYMER, RIGHT, WRONG, page, rect, says, words

from chb.figlib import FILL, FULL, figure, tint
# end

H = 3.2
TIMES = 50


@figure("m3-12-pair-that-gets-warm", size=(FULL, H), aspect="auto", kind="drawing",
        alt="Two pairs of bars that lie on each other, before and after they get 40 kelvin warmer, with the growth drawn 50 times too large. Concrete and steel both grow by 0.05 millimetres for each 100 millimetres, and their ends stay together. Polypropylene grows by 0.60 and steel by 0.05 millimetres, and the plastic stands out on both sides.")
def warm(c):
    page(c, FULL, H)
    for r, (name, a, colour, note) in enumerate((("concrete", 12, CERAMIC, "both keep step"), ("polypropylene", 150, POLYMER, "0.55 mm apart"))):
        y = 5.35 - 3.15 * r
        for k, (x, hot) in enumerate(((4.15, 0), (9.8, 1))):
            for j, (b, col) in enumerate(((12, METAL), (a, colour))):
                w = 3.4 * (1 + hot * TIMES * b * 1e-6 * 40)
                rect(c, x - w / 2, y + 0.55 * j, x + w / 2, y + 0.55 * (j + 1), colour=col, width=1.0, fill=tint(col, 0.55 if j == 0 else 0.72), layer=FILL)
            for s in (-1, 1):
                c.segment((x + s * 1.7, y - 0.35), (x + s * 1.7, y + 1.4), color="mutedtext", width=0.8, dash="dashed")
            if r == 0:
                words(c, x, 7.55, rf"\textbf{{{'40 K warmer, each one free' if k else 'before'}}}")
        words(c, 0.3, y + 0.82, name, pos="right", colour=colour, gap=0)
        words(c, 0.3, y + 0.27, "steel", pos="right", colour=METAL, gap=0)
        words(c, 9.8, y - 0.55, note, colour=WRONG if r else RIGHT)
    says(c, 13.35, 0.22, "computed for 100 mm; the growth is drawn 50 times too large")
