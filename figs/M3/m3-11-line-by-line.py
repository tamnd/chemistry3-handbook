"""M3, Chapter 11, Section 11.6. Lines beside each other become a layer, and layers become a slope with steps."""

# names
from _m3 import CERAMIC, PULL, page, rect, says, words

from chb.figlib import FULL, MARK, figure
# end

H = 2.3


@figure("m3-11-line-by-line", size=(FULL, H), kind="drawing",
        alt="Left, seen from above: a line runs to and fro over a finished layer, and a spot at its end shows where the material is added now. Right, seen from the side: seven layers of rounded lines, each shorter than the one below, and a dashed line shows the smooth slope of the plan.")
def draw(c):
    page(c, FULL, H)
    x0, y0, w, h, d = 0.5, 1.15, 5.4, 3.6, 0.4
    rect(c, x0, y0, x0 + w, y0 + h, width=1.2, fill="#EEF1F5")
    pts = []
    for k in range(6):
        y = y0 + 0.3 + d * k
        ends = (x0 + 0.3, x0 + w - 0.3) if k % 2 == 0 else (x0 + w - 0.3, x0 + 0.3)
        pts += [(ends[0], y), (ends[1] if k < 5 else x0 + 2.4, y)]
    c.path(pts, color="#8A5A2B", width=9.6)
    c.path(pts, color="#EAC899", width=8.2)
    c.circle(pts[-1], 0.22, fill=PULL, color=PULL, width=0.8, layer=MARK)
    c.path([(pts[-1][0] - 0.3, pts[-1][1] + 0.0), (pts[-1][0] - 1.25, pts[-1][1])], arrow="->", color=PULL, width=2.0, layer=MARK)
    words(c, x0 + 2.9, y0 + h - 0.55, "added now", colour=PULL)
    words(c, x0 + w / 2, 5.2, r"\textbf{one layer from above}")
    a, b, n = 7.0, 0.47, 7
    for j in range(n):
        long = 6.0 - 0.62 * j
        count = round(long / 0.42)
        for i in range(count):
            c.rounded_rect(a + 0.42 * i, y0 + b * j, a + 0.42 * (i + 1), y0 + b * (j + 1), 0.13, color="#8A5A2B", width=0.9, fill=("#EAC899", "#F3DBBB")[j % 2])
    end = [a + 0.42 * round((6.0 - 0.62 * j) / 0.42) for j in range(n)]
    c.segment((end[0] + 0.33, y0), (end[0] + 0.33 - 0.62 * n, y0 + b * n), color=CERAMIC, width=1.5, dash="dashed", layer=MARK)
    c.segment((a - 0.2, y0), (13.3, y0), width=1.3)
    words(c, 11.9, 4.05, ["the slope", "of the plan"], colour=CERAMIC)
    words(c, 10.0, 5.2, r"\textbf{a slope from the side}")
    says(c, 13.35, 0.4, "drawn, with layers that are much too thick")
