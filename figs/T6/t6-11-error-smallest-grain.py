"""T6, Chapter 11, wrong ideas. The bed gets shorter and shorter, and the price explodes."""

# names
from _t6 import page, rect, says, tint, words
from _t6_09 import CLAY, same
from _t6_11 import GAS, length, loss

from chb.figlib import FULL, figure
# end

H = 2.55


@figure("t6-11-error-smallest-grain", size=(FULL, H), kind="graph",
        alt="Four rows for grains of 3, 1, 0.3 and 0.1 millimetres. The bed is 21.7, 7.5, 2.7 and 1.6 metres long. The bar of the loss of pressure is 54, 94, 271 and 1254 kilopascals long.")
def way(c):
    page(c, FULL, H)
    words(c, 1.0, 5.9, "grain")
    words(c, 3.0, 5.9, "metres of bed")
    words(c, 4.7, 5.9, "loss of pressure of the whole bed", pos="right", gap=0, colour=GAS)
    for i, (d, metres, kpa) in enumerate(((3, 21.7, 54), (1, 7.5, 94), (0.3, 2.7, 271), (0.1, 1.6, 1254))):
        y = 5.05 - 1.0 * i
        same(length(d), metres, 1)
        same(loss(d), kpa, 0)
        words(c, 1.0, y, f"{d} mm", colour=CLAY)
        words(c, 3.0, y, f"{metres:.1f}")
        rect(c, 4.7, y - 0.28, 4.7 + 7.0 * kpa / 1254, y + 0.28, colour=GAS, width=1.0, fill=tint(GAS, 0.6))
        words(c, 4.8 + 7.0 * kpa / 1254, y, f"{kpa:,} kPa", pos="right", colour=GAS)
    says(c, 13.35, 0.4, "computed, for the model grain in a gas at 0.5 m/s")
