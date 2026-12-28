"""T6, Chapter 11, section 2. Grains in a tube. The figure that turns hangs on this one."""

# names
from _t6 import STEEL, page, says, words
from _t6_11 import grain, look, pile

from chb.figlib import FULL, figure
# end

H = 2.85


@figure("t6-11-grains-in-a-tube", size=(FULL, H), kind="drawing",
        alt="A glass tube four grains wide with round grains in it, seen from the side and from above. From the side the gaps form crooked ways from the bottom to the top. From above the grains at the wall leave wider gaps than the grains in the middle.")
def way(c):
    page(c, FULL, H)
    look()
    balls = pile()
    w, x0, y0 = 1.2, 3.2, 1.0
    for x, y, z in sorted(balls, key=lambda b: -b[1]):
        near = (1 - y / 1.5) / 2
        grain(c, x0 + w * x, y0 + w * z , 0.5 * w * 0.985, share=0.25 + 0.4 * near)
    c.segment((x0 - 2 * w, 0.95), (x0 - 2 * w, 6.9), color=STEEL, width=2.4)
    c.segment((x0 + 2 * w, 0.95), (x0 + 2 * w, 6.9), color=STEEL, width=2.4)
    words(c, x0, 0.45, "from the side")
    x1, y1 = 10.0, 3.75
    c.circle((x1, y1), 2.45, color=STEEL, width=2.4, fill="#ffffff")
    layer = sorted((b for b in balls if 1.2 < b[2] < 2.2), key=lambda b: b[2])
    s = 2.45 / 2
    for x, y, z in layer:
        grain(c, x1 + s * x, y1 + s * y, 0.5 * s * 0.985, share=0.72 - 0.3 * (z - 1.2))
    words(c, x1, 0.45, "from above, one layer")
    says(c, 13.35, 7.0, "simulated: grains that dropped one by one")
