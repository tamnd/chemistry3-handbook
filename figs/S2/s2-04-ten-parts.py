"""S2, Chapter 4, fig:boa-ten-parts. A block of ice in ten equal parts."""

from _s2 import CM, INK, SKY, Art, box, ground, page
from _s2_04 import ICE_LINE, SEA

from chb.figlib import FULL, MAIN, figure

COLOURS = "real"


@figure("s2-04-ten-parts", size=(FULL, 2.9), kind="drawing",
        alt="A wide block of ice in water, cut into ten equal flat parts that lie one on the other. The part with the number 1 is over the "
            "water. The parts 2 to 10 are under it.")
def ten_parts(c):
    page(c, FULL, 2.9)
    a, h = Art(c), CM * 2.9 - 0.05
    top, t = 6.2, 0.57
    ground(c, 0.05, 0.05, 13.41, h, floor=top, wall=SKY, under=SEA)
    for k in range(10):
        y = top - k * t
        a.shape(box(2.2, y + 0.03, 11.26, y + t - 0.03, 0.05), "#FFFFFF" if k == 0 else "#D9EFF9", ICE_LINE, 1.5)
        c.text((6.73, y + t / 2), rf"\textbf{{{k + 1}}}", size="Large", color=INK)
    for x0, x1 in ((0.05, 2.2), (11.26, 13.41)):
        a.stroke([(x0, top), (x1, top)], "#4A9CC7", 2.4, soft=False)
    c.path(box(0.05, 0.05, 13.41, h, 0.3), closed=True, color="#C9B99C", width=1.0, layer=MAIN)
