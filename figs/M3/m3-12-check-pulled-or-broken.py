"""M3, Chapter 12, section 4. Check: two broken faces from the side."""

# names
import math

from _crack import edge
from _m3 import LINE, page, rect, says, words
from _m3_12 import RESIN, thread

from chb.figlib import BACK, FILL, FULL, figure, tint
# end

H = 2.7
LONG, SHORT = (1.15, 0.0, 0.75, 1.3, 0.0, 0.95, 0.0, 1.2), (0.14, 0.05, 0.2, 0.08, 0.16, 0.04, 0.12, 0.18)


@figure("m3-12-check-pulled-or-broken", size=(FULL, H), aspect="auto", kind="drawing",
        alt="Two blocks of resin with upright threads, broken at the top. On the left long clean threads stand out of the face, and between them are deep empty holes. On the right all threads end close to the face, and there is no hole.")
def two(c):
    page(c, FULL, H)
    for name, x, outs in (("left", 3.4, LONG), ("right", 9.9, SHORT)):
        w, y0, y1 = 2.5, 1.35, 3.95
        edge = [(x + w * (2 * i / 24 - 1), y1 + 0.05 * math.sin(2.3 * i) + 0.03 * math.sin(5.1 * i + 1)) for i in range(25)]
        c.path([(x - w, y0), *edge, (x + w, y0)], closed=True, color=LINE, width=1.1, fill=tint(RESIN, 0.5), layer=BACK)
        for i, out in enumerate(outs):
            u = x - w + 0.33 + 0.62 * i
            if out == 0.0:
                rect(c, u - 0.1, y1 - 1.0, u + 0.1, y1 + 0.12, colour="#ffffff", width=0.1, fill="#ffffff", layer=FILL)
                c.path([(u - 0.1, y1), (u - 0.1, y1 - 1.0), (u + 0.1, y1 - 1.0), (u + 0.1, y1)], color=LINE, width=0.9)
                thread(c, u, y0, u, y1 - 1.05, wide=0.2)
            else:
                thread(c, u, y0, u, y1 + out, wide=0.2)
        words(c, x, 5.75, rf"\textbf{{{name}}}")
    says(c, 13.35, 0.3, "drawn")
