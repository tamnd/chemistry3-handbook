"""T6, Chapter 11, section 5. Liquid that runs over grains, with gas between them."""

# names
import math

from _t6 import A, FILL, LINE, mol, page, says, soft, tint, words
from _t6_09 import CLAY
from _t6_11 import GAS, LIQUID, grain, packed

from chb.figlib import FULL, figure
# end

H = 3.0


@figure("t6-11-trickle", size=(FULL, H), kind="drawing",
        alt="On the left grains in a vessel. Blue liquid runs down over them in thin films and hangs in drops between them, and gas goes down through the open gaps. On the right one grain, enlarged: gas, then a film of liquid, then the grain with its pores. A must cross all three.")
def way(c):
    page(c, FULL, H)
    x0, x1 = 0.8, 5.4
    c.path([(x0, 6.7), (x0, 1.2)], color=LINE, width=2.2)
    c.path([(x1, 6.7), (x1, 1.2)], color=LINE, width=2.2)
    spots = packed(x0 + 0.05, 1.3, x1 - 0.05, 6.1, 0.42)
    for i, (x, y) in enumerate(spots):
        wet = (i * 5) % 7 != 0
        if wet:
            c.circle((x, y), 0.42, fill=tint(LIQUID, 0.5), color=LIQUID, width=0.8, layer=FILL)
        grain(c, x, y, 0.33, share=0.5 if wet else 0.7)
    for k in range(4):
        x = 1.4 + 1.1 * k
        c.path([(x, 7.0), (x, 6.35)], color=LIQUID, width=1.8, arrow="->")
        if k < 3:
            c.path([(x + 0.55, 7.0), (x + 0.55, 6.35)], color=GAS, width=1.8, arrow="->", dash="dashed")
    words(c, 3.1, 0.75, "Blue: liquid. Pale grains are dry.")
    gx, gy = 12.9, 1.0
    for r, colour, share in ((4.6, LIQUID, 0.62), (4.0, CLAY, 0.55)):
        c.path([(gx - r * math.sin(a), gy + r * math.cos(a)) for a in [math.pi / 2 * i / 40 for i in range(41)]] + [(gx, gy)], closed=True, color=colour, width=1.4, fill=tint(colour, share), layer=FILL)
    road = [(7.3, 5.9), (8.4, 5.25), (9.25, 4.2), (9.9, 3.9), (10.5, 3.2)]
    c.path(soft(road), color=A, width=1.6, arrow="->")
    for x, y in ((7.3, 5.9), (8.0, 5.5), (9.38, 4.12)):
        mol(c, x, y, "A", 0.1)
    mol(c, 10.62, 3.08, "B", 0.1)
    words(c, 7.4, 4.6, "gas", colour=GAS)
    words(c, 7.45, 2.4, "film of liquid", colour=LIQUID, pos="center")
    c.segment((8.05, 2.55), (8.75, 2.75), color=LIQUID, width=0.8)
    words(c, 11.4, 2.2, "grain with pores")
    says(c, 13.35, 0.35, "drawn, not to scale")
