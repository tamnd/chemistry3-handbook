"""T6, Chapter 13, section 6. Light on its way into a liquid."""

from _t6 import LINE, curve, page, plot, rect, says, words
from _t6_13 import left, shine, through

from chb.figlib import BACK, FULL, figure

H = 2.95


@figure("t6-13-light-in-a-layer", size=(FULL, H), kind="graph",
        alt="Three layers of liquid, lit from the left, for 1, 3 and 10 millimoles per litre. In the first the yellow light fades over the whole 10 millimetres and a tenth is left. In the third all is dark after 2 millimetres. Below, the three curves of the light that is left: 0.10, 0.001 and nothing at 10 millimetres.")
def draw(c):
    page(c, FULL, H)
    for k, conc in enumerate((1, 3, 10)):
        y = 6.6 - 0.62 * k
        for i in range(60):
            u = through((i + 0.5) / 6, conc)
            rect(c, 1.4 + 0.15 * i, y - 0.22, 1.4 + 0.15 * (i + 1) + 0.005, y + 0.22, colour=None, width=0, fill=shine(u), layer=BACK)
        rect(c, 1.4, y - 0.22, 10.4, y + 0.22, colour=LINE, width=1.0)
        c.arrow((0.55, y), (1.3, y), color="#C98A00", width=2.0)
        words(c, 10.65, y, f"{conc} mmol/L", pos="right")
    at = plot(c, (1.4, 1.3, 10.4, 3.75), (0, 10), (0, 1), (0, 2, 4, 6, 8, 10), (0, 0.5, 1), "depth, mm", "light left", grid=True)
    for conc, dash in ((1, "solid"), (3, "dashed"), (10, "dotted")):
        curve(c, at, lambda d, q=conc: through(d, q), 0, 10, colour=LINE, width=2.0, dash=dash)
    for u, v, what in ((5.0, 0.44, "1"), (1.9, 0.42, "3"), (0.68, 0.4, "10")):
        words(c, *at(u, v), what)
    says(c, 13.35, 0.2, "model, computed")
