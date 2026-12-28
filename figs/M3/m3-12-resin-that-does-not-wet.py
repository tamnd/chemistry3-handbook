"""M3, Chapter 12, section 4. Resin that wets the threads, and resin that leaves air between them."""

# names
import math

from _m3 import GREY, LINE, RIGHT, WRONG, arrow, page, rect, says, words
from _m3_12 import FIBRE, RESIN

from chb.figlib import BACK, FILL, FULL, figure, tint
# end

H = 3.0
WHERE = ((-1.0, 0.98), (0.02, 1.1), (1.05, 0.95), (-1.35, 0.05), (-0.31, 0.06), (0.75, 0.0), (-0.95, -0.92), (0.1, -0.95), (1.32, -0.88))


@figure("m3-12-resin-that-does-not-wet", size=(FULL, H), aspect="auto", kind="drawing",
        alt="Two square windows with nine round threads each in the same places. On the left the resin fills all the room, also the narrow gaps. On the right three white bubbles sit in the narrow gaps where threads touch or nearly touch, and an arrow points at one of them.")
def wet(c):
    page(c, FULL, H)
    r = 0.5
    for x, good in ((3.4, True), (9.0, False)):
        y, w = 3.95, 2.05
        rect(c, x - w, y - 1.75, x + w, y + 1.75, colour=LINE, width=1.1, fill=tint(RESIN, 0.5), layer=BACK)
        if not good:
            for i, j, wide in ((3, 4, 0.31), (7, 8, 0.27), (1, 2, 0.29)):
                (a, b), (p, q) = WHERE[i], WHERE[j]
                m, n = (a + p) / 2, (b + q) / 2
                t = math.atan2(q - b, p - a) + math.pi / 2
                pts = [(0.62 * math.cos(math.pi * k / 24) * math.cos(t) - wide * math.sin(math.pi * k / 24) * math.sin(t), 0.62 * math.cos(math.pi * k / 24) * math.sin(t) + wide * math.sin(math.pi * k / 24) * math.cos(t)) for k in range(48)]
                c.polygon([(x + m + u, y + n + v) for u, v in pts], fill="#ffffff", color=GREY, width=1.1, layer=BACK)
        for a, b in WHERE:
            c.circle((x + a, y + b), r, fill=tint(FIBRE, 0.45), color=FIBRE, width=1.1, layer=FILL)
        words(c, x, 6.45, r"\textbf{it wets}" if good else r"\textbf{it does not wet}", colour=RIGHT if good else WRONG)
        words(c, x, 1.75, "resin in all gaps" if good else "air stays in the narrow gaps", colour="mutedtext")
    arrow(c, 11.85, 5.52, 9.62, 5.47, colour=WRONG, width=1.6)
    words(c, 11.95, 5.52, "bubble", pos="right", colour=WRONG)
    words(c, 11.95, 3.0, "thread", pos="right", colour=FIBRE)
    c.segment((11.85, 3.0), (10.75, 3.05), color=FIBRE, width=1.2)
    says(c, 13.35, 0.25, "drawn, not to scale")
