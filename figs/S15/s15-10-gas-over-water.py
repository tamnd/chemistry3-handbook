"""S15, Chapter 10, fig:lit-gas-over-water. A tube with gas over water, and the eye at the height of the water."""

from _s15 import MARK, WATER, page
from _s15_10 import words

from chb.figlib import FILL, FULL, figure, tint


@figure("s15-10-gas-over-water", size=(0.95 * FULL, 2.9), kind="drawing",
        alt="A glass tube with a scale stands upside down in a bowl of water. In its upper part is a gas down to the mark 48 mL. The water in the tube stands a little higher than the water in the bowl. An eye is at the height of the water in the tube.")
def draw(c):
    page(c, 0.95 * FULL, 2.9)
    x, w, bot, top = 4.6, 1.1, 1.0, 6.7
    z = lambda v: top - 0.35 - v * 0.0875                 # height of the mark v mL
    c.path([(1.6, 2.0), (1.6, 0.6), (8.0, 0.6), (8.0, 2.0)], width=1.4)
    c.path([(1.6, 1.5), (8.0, 1.5), (8.0, 0.6), (1.6, 0.6)], closed=True, color=None, fill=tint(WATER, 0.82), layer=FILL)
    c.segment((1.6, 1.5), (8.0, 1.5), color=WATER, width=1.0)
    c.path([(x, bot), (x, z(48)), (x + w, z(48)), (x + w, bot)], closed=True, color=None, fill=tint(WATER, 0.72), layer=FILL)
    c.path([(x, z(48) + 0.1), (x + 0.25, z(48) + 0.01), (x + w / 2, z(48)), (x + w - 0.25, z(48) + 0.01), (x + w, z(48) + 0.1)], color=WATER, width=1.2)
    c.path([(x, bot), (x, top - 0.25), (x + 0.3, top), (x + w - 0.3, top), (x + w, top - 0.25), (x + w, bot)], width=1.4)
    for v in range(0, 51, 2):
        c.segment((x + w, z(v)), (x + w - (0.34 if v % 10 == 0 else 0.18), z(v)), width=0.7)
        if v % 10 == 0:
            words(c, x + w + 0.08, z(v), str(v), pos="right", gap=0)
    c.segment((x + w + 0.75, z(48)), (10.6, z(48)), color=MARK, width=0.8, dash="dashed")
    c.path([(10.7, z(48)), (11.05, z(48) + 0.24), (11.45, z(48) + 0.24), (11.8, z(48)), (11.45, z(48) - 0.24), (11.05, z(48) - 0.24)], closed=True, width=1.1, fill="white")
    c.circle((11.15, z(48)), 0.15, width=0.7, fill="ink")
    words(c, 11.2, z(48) + 1.1, ["the eye at the", "height of the water"], color=MARK)
    words(c, 11.2, z(48) - 0.7, "48 mL", color=MARK)
    words(c, x + w / 2, z(24), "gas")
    words(c, x + w + 0.55, z(0), "mL", pos="right", gap=0)
    words(c, 2.9, 1.05, "water")
