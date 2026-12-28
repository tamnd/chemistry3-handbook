"""M3, Chapter 4, section 4. A window with square corners and one with round corners, in a skin that is pulled."""

# names
from _crack import plate
from _m3 import CRACK, LINE, PULL, dot, page, says, soft, words

from chb.figlib import FULL, figure
# end

H = 2.7


@figure("m3-04-round-corner-of-a-window", size=(FULL, H), kind="drawing",
        alt="Two plates with a window each. The first window has square corners, and at every corner lines of force turn sharply and a red dot marks the crowd. The second window has wide round corners, and the lines bend slowly round them.")
def window(c):
    page(c, FULL, H)
    for k, (r, name) in enumerate(((0.02, "square corners: the lines turn sharply"), (0.75, "round corners: they turn slowly"))):
        x, y = 3.45 + 6.8 * k, 3.75
        plate(c, x - 3.0, y - 2.3, x + 3.0, y + 2.3)
        c.rounded_rect(x - 1.25, y - 0.95, x + 1.25, y + 0.95, r, color=LINE, width=1.4, fill="#ffffff")
        for i in range(5):
            d = 0.12 + (0.13 + 0.03 * k) * i + 0.012 * i * i * (1 + 0 * k)
            for side in (-1, 1):
                far = side * (0.32 + 0.58 * i)
                near = side * (1.25 + d)
                h = 0.95
                if r < 0.1:
                    pts = [(x + far, y + 2.3), (x + far, y + 1.75), (x + near * 0.97, y + h + 0.12 + 0.05 * i), (x + near, y + h * 0.75), (x + near, y)]
                else:
                    pts = [(x + far, y + 2.3), (x + far, y + 1.85), (x + far + 0.62 * (near - far), y + h + 0.28 + 0.03 * i), (x + near, y + 0.4), (x + near, y)]
                upper = soft(pts, times=3)
                c.path(upper, color=PULL, width=1.1)
                c.path([(u, 2 * y - v) for u, v in upper], color=PULL, width=1.1)
        if r < 0.1:
            for sx in (-1, 1):
                for sy in (-1, 1):
                    dot(c, x + sx * 1.3, y + sy * 1.0, colour=CRACK, r=0.1)
        words(c, x, 1.05, name)
    says(c, 13.35, 0.25, "drawn by hand, not computed")
