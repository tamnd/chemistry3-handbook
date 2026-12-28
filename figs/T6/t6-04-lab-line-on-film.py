"""T6, Chapter 4, paper lab. The enlarged map to copy, with the first line half drawn, a ruler and a pencil."""

# names
import math

from _t6 import B, BACK, FILL, MADE, MARK, page, says, tint, words
from _t6_04 import FIRST_T, FIRST_X, RISE, chart, limit

from chb.figlib import FULL, figure
# end

H = 3.55


@figure("t6-04-lab-line-on-film", size=(FULL, H), kind="drawing",
        alt="A map on squared paper: temperature from 180 to 480 degrees, conversion from 0.86 to 1, with the falling curve of equilibrium. A ruler lies along two pencil crosses at 403 degrees and 0.86 and at 420 degrees and 1. A pencil draws the line up to the curve.")
def way(c):
    page(c, FULL, H)
    at = chart(c, (1.6, 1.4, 11.9, 7.7), ts=(180, 480), xs=(0.86, 1.0), tt=tuple(range(180, 481, 40)), xx=(0.86, 0.88, 0.90, 0.92, 0.94, 0.96, 0.98, 1.0), digits=2)
    for i in range(31):
        c.segment(at(180 + 10 * i, 0.86), at(180 + 10 * i, 1), color="light", width=0.35, layer=BACK)
    for i in range(29):
        c.segment(at(180, 0.86 + 0.005 * i), at(480, 0.86 + 0.005 * i), color="light", width=0.35, layer=BACK)
    limit(c, at, 180, 480, width=2.2)
    p, q = at(300 + RISE * 0.86, 0.86), at(300 + RISE, 1)
    u = ((q[0] - p[0]) / math.dist(p, q), (q[1] - p[1]) / math.dist(p, q))
    n = (u[1], -u[0])
    a, b = (p[0] - 0.4 * u[0], p[1] - 0.4 * u[1]), (q[0] + 0.5 * u[0], q[1] + 0.5 * u[1])
    c.path([a, b, (b[0] + 0.75 * n[0], b[1] + 0.75 * n[1]), (a[0] + 0.75 * n[0], a[1] + 0.75 * n[1])], closed=True, color=B, width=1.2, fill=tint(B, 0.75), layer=FILL)
    for k in range(1, 34):
        s = 0.2 * k
        d = 0.24 if k % 5 == 0 else 0.13
        c.segment((a[0] + s * u[0], a[1] + s * u[1]), (a[0] + s * u[0] + d * n[0], a[1] + s * u[1] + d * n[1]), color=B, width=0.7)
    for x, y in (p, q):
        c.segment((x - 0.13, y - 0.13), (x + 0.13, y + 0.13), color="ink", width=1.6, layer=MARK)
        c.segment((x - 0.13, y + 0.13), (x + 0.13, y - 0.13), color="ink", width=1.6, layer=MARK)
    e = at(FIRST_T, FIRST_X)
    c.path([p, e], color=MADE, width=2.4)
    c.path([e, (e[0] - 0.12, e[1] + 0.3), (e[0] - 0.75, e[1] + 1.1), (e[0] - 0.98, e[1] + 0.93), (e[0] - 0.3, e[1] + 0.12)], closed=True, color="ink", width=1.0, fill=tint(MADE, 0.6), layer=MARK)
    words(c, at(322, 0)[0], at(0, 0.885)[1], ["1. two crosses", "2. a ruler", "3. up to the curve"], pos="right")
    words(c, *at(190, 0.985), "equilibrium", pos="right")
    says(c, 13.35, 0.3, "computed")
