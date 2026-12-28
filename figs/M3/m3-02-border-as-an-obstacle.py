"""M3, Chapter 2, Section 2.3. A row that slides stops at a border."""

# names
import math

from _m3 import CRACK, page, says, words
from _micro import BORDER, SHADES, rows

from chb.figlib import FULL, LABEL, MARK, figure
# end

H = 2.0


@figure("m3-02-border-as-an-obstacle", size=(FULL, H), kind="drawing",
        alt="Two grains with a border between them. In the left one the rows rise to the right, and two half arrows show the upper part sliding over the lower part along one red row. The red row ends at the border. In the right grain the rows fall, and no row goes on in the old direction.")
def draw(c):
    page(c, FULL, H)
    left, right = [(0.4, 0.9), (6.3, 0.9), (7.1, 4.2), (0.4, 4.2)], [(6.3, 0.9), (13.06, 0.9), (13.06, 4.2), (7.1, 4.2)]
    c.path(left, closed=True, fill=SHADES[2], color=BORDER, width=1.4)
    c.path(right, closed=True, fill=SHADES[4], color=BORDER, width=1.4)
    rows(c, left, 0, 0, 14, 0.24)
    rows(c, right, 0, 0, -36, 0.24)
    t = math.radians(14)
    u, v = math.cos(t), math.sin(t)
    h = round((2.62 * u - 6.7 * v) / 0.24) * 0.24
    def on(x, off=0.0):
        return x, (h + off + x * v) / u
    c.segment(on(0.45), on(6.68), color=CRACK, width=2.4, layer=MARK)
    c.path([on(2.2, 0.33), on(4.4, 0.33)], arrow="->", color=CRACK, width=2.0, layer=LABEL)
    c.path([on(4.4, -0.33), on(2.2, -0.33)], arrow="->", color=CRACK, width=2.0, layer=LABEL)
    c.circle(on(6.7), 0.13, fill=CRACK, color=CRACK, layer=LABEL)
    words(c, 3.2, 4.55, "a row slides")
    words(c, 7.1, 4.55, "it stops")
    words(c, 10.6, 4.55, "here the rows run another way")
    says(c, 13.35, 0.35, "drawn, the idea only")
