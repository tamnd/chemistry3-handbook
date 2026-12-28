import math

from _p8 import EDGE, GREY, REPEL, STRUT, WATER, page, tint
from _p8_curve import arc

from chb.figlib import FILL, FULL, MARK, figure

COLOURS = "real"


@figure("p8-02-summary-curves", size=(FULL, 2.7), kind="drawing",
        alt="In the middle at the top the words: a curve costs 2 gamma over r. Four pictures below: a drop with arrows for the pressure, a drop with arrows of vapour, a "
            "hill with a ball on its side for the birth, and a rod of ice in a hole for the melting. Each has its formula.")
def summary(c):
    page(c, FULL, 2.7)
    c.text((6.7, 6.3), STRUT + r"a curved edge costs $2\gamma/r$ for each unit of volume")
    y = 3.75
    xs = (1.75, 5.05, 8.35, 11.65)
    for x in xs:
        c.arrow((6.7 + 0.5 * (x - 6.7), 5.95), (x, 5.25), color=GREY, width=0.9)
    x = xs[0]
    c.circle((x, y), 0.95, color=EDGE, width=1.4, fill=tint(WATER, 0.65), layer=FILL)
    for a in range(0, 360, 60):
        c.arrow(arc(x, y, 0.3, a, 0)[0], arc(x, y, 0.88, a, 0)[0], color=REPEL, width=1.4, layer=MARK)
    x = xs[1]
    c.circle((x, y), 0.6, color=EDGE, width=1.4, fill=tint(WATER, 0.65), layer=FILL)
    for a in range(30, 390, 60):
        c.arrow(arc(x, y, 0.68, a, 0)[0], arc(x, y, 1.15, a, 0)[0], color=EDGE, width=1.4, layer=MARK)
    x = xs[2]
    put = lambda u: (x - 1.15 + 1.45 * u, y - 0.75 + 3.0 * (u * u - u ** 3 / 1.5) * 1.35)  # noqa: E731
    c.path([put(1.55 * k / 60) for k in range(61)], color=GREY, width=2.2)
    p = put(1.0)
    c.circle((p[0], p[1] + 0.18), 0.16, color=EDGE, width=1.0, fill=tint(WATER, 0.4), layer=MARK)
    x = xs[3]
    c.polygon([(x - 1.2, y - 0.75), (x + 1.2, y - 0.75), (x + 1.2, y + 0.75), (x - 1.2, y + 0.75)], color=GREY, width=1.0, fill=tint(WATER, 0.45), layer=FILL)
    c.path([(x - 1.2, y - 0.5), *arc(x + 0.35, y, 0.5, -90, 90), (x - 1.2, y + 0.5)], closed=True, color=EDGE, width=1.2, fill="#DCEAF7", layer=MARK)
    c.text((x - 0.4, y), "ice")
    for x, words, law in zip(xs, ("pressure", "vapour", "birth", "melting"),
                             (r"$\Delta p = \dfrac{2\gamma}{r}$", r"$\ln x = \dfrac{l_\mathrm{K}}{r}$", r"$r^* = \dfrac{l_\mathrm{K}}{\ln x}$", r"$T_\mathrm{m}-T = \dfrac{C}{r}$"), strict=True):
        c.text((x, 2.1), STRUT + words, color=EDGE)
        c.text((x, 1.15), law)
    assert math.isclose(put(0)[1], y - 0.75)
