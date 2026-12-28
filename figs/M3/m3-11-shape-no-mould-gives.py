"""M3, Chapter 11, Section 11.6. A bent channel inside a block, and a body with a net of holes for bone."""

# names
from _m3 import CRACK, LINE, page, rect, says, words

from chb.figlib import FILL, FULL, MARK, figure
# end

H = 2.35


@figure("m3-11-shape-no-mould-gives", size=(FULL, H), kind="drawing",
        alt="Left, a block cut open: a channel enters at the left side, goes round four corners and leaves at the right. A drill that comes from the left stops at the first corner. Right, a body with a solid middle and a net of struts at its right side, and bone that has grown into the holes of the net.")
def draw(c):
    page(c, FULL, H)
    rect(c, 0.5, 1.2, 6.2, 5.0, width=1.4, fill="#C9D0DA", layer=FILL)
    way = [(0.5, 2.0), (1.9, 2.0), (1.9, 4.2), (3.4, 4.2), (3.4, 2.0), (4.8, 2.0), (4.8, 4.2), (6.2, 4.2)]
    c.path(way, color=LINE, width=15.5)
    c.path(way, color="#DDEEF7", width=13.2)
    for x in (0.42, 6.28):
        c.segment((x, 1.6), (x, 4.6), color="#FFFFFF", width=3.4, layer=MARK)
    c.segment((0.5, 1.2), (0.5, 1.73), width=1.4, layer=MARK)
    c.segment((0.5, 2.27), (0.5, 5.0), width=1.4, layer=MARK)
    c.segment((6.2, 1.2), (6.2, 3.93), width=1.4, layer=MARK)
    c.segment((6.2, 4.47), (6.2, 5.0), width=1.4, layer=MARK)
    c.path([(0.08, 2.0), (1.6, 2.0)], arrow="->", color=CRACK, width=2.0, layer=MARK)
    words(c, 1.35, 1.5, "a drill", colour=CRACK)
    words(c, 3.35, 5.35, r"\textbf{a channel with corners}")
    x0, y0, s = 7.4, 1.2, 0.58
    rect(c, x0, y0, x0 + 2.3, 5.0, width=1.4, fill="#C9D0DA", layer=FILL)
    c.path([(x0 + 2.3, y0), (13.2, y0), (12.9, 2.2), (13.2, 3.4), (12.95, 4.3), (13.2, 5.0), (x0 + 2.3, 5.0)], closed=True, color="#B9986B", width=1.0, fill="#F7EBCF", layer=FILL)
    for i in range(3):
        for j in range(4):
            u, v, a = x0 + 2.3 + s * i, y0 + 0.95 * j, 0.95
            if i % 2 == 0:
                c.path([(u, v), (u + s, v + a / 2), (u, v + a)], color="#4A566A", width=4.2)
            else:
                c.path([(u + s, v), (u, v + a / 2), (u + s, v + a)], color="#4A566A", width=4.2)
    c.segment((x0 + 2.3, y0), (x0 + 2.3, 5.0), color="#4A566A", width=2.0, layer=MARK)
    words(c, x0 + 1.15, 3.1, ["solid", "middle"])
    words(c, 12.25, 3.1, "bone")
    words(c, 10.3, 5.35, r"\textbf{a net that bone can grow into}")
    says(c, 13.35, 0.45, "drawn")
