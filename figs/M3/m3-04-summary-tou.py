"""M3, Chapter 4, summary. The four words and the crack on one page."""

# names
import math

from _crack import crack, plate
from _m3 import CRACK, METAL, PULL, RIGHT, arrow, curve, dot, page, says, words

from chb.figlib import FILL, FULL, MARK, figure, tint
# end

H = 3.3


@figure("m3-04-summary-tou", size=(FULL, H), aspect="auto", kind="drawing",
        alt="Left, a curve of stress against strain with four marks: the slope at the start is stiff, the end of the spring is the yield strength, the highest point is strong, the area below is tough. A small sign beside it says that hard is another test. Right, a plate that is pulled up and down, with a crack of the length two a in its middle, and the equation K equals sigma times the root of pi a below it.")
def summary(c):
    page(c, FULL, H)
    x0, y0, x1, y1 = 1.0, 1.6, 7.4, 7.0

    def f(u):                                             # a drawn curve, u from 0 to 1
        return 9.0 * u if u < 0.06 else 0.54 + 0.33 * (1 - math.exp(-5 * (u - 0.06))) - 0.45 * max(0, u - 0.72) ** 1.4

    pts = [(x0 + 6.0 * i / 100, y0 + 5.0 * f(i / 100)) for i in range(101)]
    c.path([(x0, y0), *pts, (pts[-1][0], y0)], closed=True, color=None, width=0, fill=tint(METAL, 0.8), layer=FILL)
    c.path(pts, color=METAL, width=2.4)
    c.path([(x0, y0), (x1, y0)], arrow="->", width=1.0)
    c.path([(x0, y0), (x0, y1)], arrow="->", width=1.0)
    words(c, x0 - 0.3, y1 + 0.35, "stress", pos="right", colour="mutedtext")
    words(c, (x0 + x1) / 2, y0 - 0.4, "strain", colour="mutedtext")
    c.path([(x0 + 0.9, 2.5), (x0 + 0.22, 2.9)], arrow="->", color=PULL, width=1.4)
    words(c, x0 + 0.95, 2.45, [r"\textbf{stiff}, $E$: the slope"], pos="right", colour=PULL)
    dot(c, *pts[6], colour=RIGHT)
    words(c, pts[6][0] + 0.15, pts[6][1] - 0.35, r"it yields, $\sigma_\mathrm{y}$", pos="right", colour=RIGHT)
    top = max(pts, key=lambda p: p[1])
    dot(c, *top, colour=CRACK)
    words(c, top[0], top[1] + 0.42, r"\textbf{strong}, $\sigma_\mathrm{m}$: the top", colour=CRACK)
    words(c, 4.3, 3.45, r"\textbf{tough}: the area")
    # the plate with a crack
    px, py = 10.8, 4.75
    plate(c, px - 1.8, py - 1.5, px + 1.8, py + 1.5, colour=METAL)
    for k in range(-2, 3):
        arrow(c, px + 0.7 * k, py + 1.55, px + 0.7 * k, py + 2.15, width=1.6)
        arrow(c, px + 0.7 * k, py - 1.55, px + 0.7 * k, py - 2.15, width=1.6)
    c.polygon([(px - 0.8, py), (px, py + 0.13), (px + 0.8, py), (px, py - 0.13)], fill="#ffffff", color=CRACK, width=1.5, layer=MARK)
    c.path([(px - 0.8, py - 0.4), (px + 0.8, py - 0.4)], arrow="<->", color=CRACK, width=1.0)
    words(c, px, py - 0.75, "$2a$", colour=CRACK)
    words(c, px, py + 0.7, "does it run?")
    words(c, px + 2.0, py + 1.85, r"$\sigma$", colour=PULL)
    words(c, px, 1.85, r"$K = \sigma\sqrt{\pi a}$ against $K_\mathrm{Ic}$")
    says(c, 13.35, 0.3, "drawn; hard is another test, with a scratch or a dent")
