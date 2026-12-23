"""S15, Chapter 10, fig:lit-press-it-smaller. The same gas at 1 bar and at 2 bar."""

from _s15 import MARK, page
from _s15_10 import vm, words

from chb.figlib import FULL, figure, tint
from chb.figlib import chem as ch


@figure("s15-10-press-it-smaller", size=(0.8 * FULL, 2.25), kind="particles",
        alt="Two boxes with a lid that can move and six molecules in each. At 1 bar the gas is 24.8 L. At 2 bar the lid is half as high and the gas is 12.4 L.")
def draw(c):
    page(c, 0.8 * FULL, 2.25)
    k, w, y = 3.4 / 24.8, 2.6, 1.25
    for x, p in ((1.8, 1), (6.4, 2)):
        v = vm(25, p)
        top = y + k * v
        ch.fill(c, ch.box(c, x, y, x + w, top), {"N2": 6}, r=0.16, seed=12)
        c.path([(x, y), (x, 5.2)], width=1.2)
        c.path([(x + w, y), (x + w, 5.2)], width=1.2)
        c.rounded_rect(x + 0.03, top, x + w - 0.03, top + 0.17, 0.02, width=0.8, fill=tint("ink", 0.6))
        for i in range(p):
            c.arrow((x + w / 2 + 0.7 * (i - (p - 1) / 2), top + 0.75), (x + w / 2 + 0.7 * (i - (p - 1) / 2), top + 0.22), color=MARK, width=1.4)
        words(c, x + w / 2, 0.85, [f"{p} bar", f"{v:.1f} L"])
