"""S15, Chapter 10, fig:lit-warm-the-litre. One mole of a gas at three temperatures. The still picture of interactive/warm-the-litre."""

from _s15 import MARK, page
from _s15_10 import vm, words

from chb.figlib import FULL, figure, tint
from chb.figlib import chem as ch


@figure("s15-10-warm-the-litre", size=(0.95 * FULL, 2.35), kind="particles",
        alt="Three boxes with a lid that can move, on equal floors, with six molecules in each. At 0 degrees 22.7 L, at 25 degrees 24.8 L, at 37 degrees 25.8 L. The lid stands higher when the gas is warmer.")
def draw(c):
    page(c, 0.95 * FULL, 2.35)
    k, w, y = 3.3 / 25.8, 2.3, 1.25
    for x, t, s in ((0.9, 0, 3), (5.2, 25, 3), (9.5, 37, 3)):
        v = vm(t, 1)
        top = y + k * v
        ch.fill(c, ch.box(c, x, y, x + w, top), {"N2": 6}, r=0.17, seed=s)
        c.path([(x, y), (x, 5.1)], width=1.2)
        c.path([(x + w, y), (x + w, 5.1)], width=1.2)
        c.rounded_rect(x + 0.03, top, x + w - 0.03, top + 0.17, 0.02, width=0.8, fill=tint("ink", 0.6))
        words(c, x + w / 2, 0.85, [f"{t} °C", f"{v:.1f} L"])
    c.segment((0.5, y + k * vm(0, 1)), (12.2, y + k * vm(0, 1)), color=MARK, width=0.7, dash="dashed")
    words(c, 6.35, 5.6, "one mole each, and the pressure is 1 bar", color="mutedtext")
