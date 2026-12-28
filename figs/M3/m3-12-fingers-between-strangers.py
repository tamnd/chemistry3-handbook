"""M3, Chapter 12, section 4. A coat of molecules with two different ends between glass and resin."""

# names
import random

from _m3 import GREY, LINE, PULL, page, rect, says, soft, words
from _m3_12 import FIBRE, PROTEIN, RESIN

from chb.figlib import BACK, FILL, FULL, MAIN, figure, tint
# end

H = 3.0


@figure("m3-12-fingers-between-strangers", size=(FULL, H), aspect="auto", kind="drawing",
        alt="Two pictures of the face between glass below and resin above. On the left both just touch, and a thin empty gap opens at one side. On the right a row of small molecules stands between them. Each has a square head that sits on the glass, a short string, and a round head that sits among the chains of the resin.")
def fingers(c):
    page(c, FULL, H)
    dice = random.Random(8)
    for x, coat in ((3.6, False), (10.0, True)):
        w, y = 3.05, 3.0
        rect(c, x - w, y - 1.25, x + w, y, colour=FIBRE, width=1.1, fill=tint(FIBRE, 0.62), layer=BACK)
        up = y + (0.0 if coat else 0.12)
        rect(c, x - w, up, x + w, up + 2.7, colour=LINE, width=1.1, fill=tint(RESIN, 0.55), layer=BACK)
        for k in range(4 if coat else 5):
            v = up + (0.85 if coat else 0.35) + 0.38 * k
            pts = [(x - w + 0.1 + (2 * w - 0.2) * i / 8, v + dice.uniform(-0.14, 0.14)) for i in range(9)]
            c.path(soft(pts), color=GREY, width=1.2)
        if coat:
            for k in range(9):
                u = x - w + 0.42 + 0.65 * k
                top = 0.92 + dice.uniform(-0.05, 0.25)
                c.path(soft([(u, y + 0.12), (u - 0.08, y + 0.35), (u + 0.08, y + 0.6), (u, y + top)]), color=PULL, width=1.6)
                rect(c, u - 0.13, y - 0.02, u + 0.13, y + 0.24, colour=FIBRE, width=0.8, fill=FIBRE, layer=MAIN)
                c.circle((u, y + top), 0.13, fill=PROTEIN, color=PROTEIN, width=0.6)
        else:
            rect(c, x - w, y, x + w, up, colour="#ffffff", width=0.1, fill="#ffffff", layer=FILL)
        words(c, x, y - 0.65, "glass")
        words(c, x, up + 2.35, "resin")
        words(c, x, 6.3, r"\textbf{with a coat}" if coat else r"\textbf{bare}")
    words(c, 3.6, 1.3, "they touch and hold badly", colour="mutedtext")
    rect(c, 7.05, 1.17, 7.31, 1.43, colour=FIBRE, width=0.8, fill=FIBRE, layer=MAIN)
    words(c, 7.4, 1.3, "holds on to glass", pos="right", colour="mutedtext")
    c.circle((10.6, 1.3), 0.13, fill=PROTEIN, color=PROTEIN, width=0.6)
    words(c, 10.8, 1.3, "holds on to resin", pos="right", colour="mutedtext")
    says(c, 13.35, 0.3, "drawn, not to scale")
