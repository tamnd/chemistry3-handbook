"""P7, Chapter 1, fig:mob-drag-balance. Push and drag on an ion that has its steady speed."""

from _p7 import STRUT, WATER, ion, page, tint

from chb.figlib import BACK, figure
from chb.figlib import physics as ph


@figure("p7-01-drag-balance", size=(4.8, 1.9), kind="drawing",
        alt="A plus ion in water between a plus plate on the left and a minus plate on the right. An arrow to the right is the "
            "push of the field, an equally long arrow to the left is the drag of the water. A dashed arrow above the ion shows "
            "its steady speed to the right.")
def balance(c):
    page(c, 4.8, 1.9)
    x0, x1, y0, y1 = 1.0, 11.2, 0.35, 4.4
    c.path([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], closed=True, color=None, fill=tint(WATER, 0.9), layer=BACK)
    for x, sign in ((x0 - 0.35, "+"), (x1, "-")):
        c.path([(x, y0), (x + 0.35, y0), (x + 0.35, y1), (x, y1)], closed=True, width=0.8, fill=tint("#57606B", 0.5))
        for y in (1.0, 2.37, 3.75):
            c.label((x + 0.175, y), sign, pos="center")
    m, y = 6.1, 2.2
    push = 2.6
    ph.force(c, (m + 0.42, y), (push, 0), color="ink")
    ph.force(c, (m - 0.42, y), (-push, 0), color="ink")
    ion(c, m, y, 1, 0.42)
    c.text((m + 0.5 + push / 2, y - 0.2), STRUT + "push of the field", pos="below", gap=0)
    c.label((m + 0.5 + push / 2, y + 0.12), r"|z|eE", pos="above")
    c.text((m - 0.5 - push / 2, y - 0.2), STRUT + "drag of the water", pos="below", gap=0)
    c.label((m - 0.5 - push / 2, y + 0.12), r"6\pi\eta_{\mathrm{v}} r v", pos="above")
    c.arrow((m - 0.6, y + 1.05), (m + 0.6, y + 1.05), width=1.0, dash="dashed")
    c.text((m, y + 1.15), STRUT + "steady speed", pos="above", gap=0)
