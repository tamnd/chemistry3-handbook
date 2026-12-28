"""M3, Chapter 12, problems. Three broken parts from the side and from above."""

# names
import math

from _crack import edge
from _m3 import GREY, LINE, page, rect, says, words
from _m3_12 import FIBRE, RESIN, thread

from chb.figlib import BACK, FILL, FULL, figure, tint
# end

H = 3.5
# how far each thread stands out; None means an empty hole
OUTS = {"A": (1.2, None, 0.9, 1.35, None, 1.05), "B": (0.42, 0.25, None, 0.5, 0.3, 0.45), "C": (0.0, 0.0, 0.0, 0.0, 0.0, 0.0)}


@figure("m3-12-problem-broken-face", size=(FULL, H), aspect="auto", kind="drawing",
        alt="Three broken parts, A, B and C, each from the side and from above. A: long clean threads stand out, there are deep holes, and small bubbles sit beside the threads. B: short threads stand out, and there are a few holes. C: all threads end in the face, and there is no hole.")
def faces(c):
    page(c, FULL, H)
    for k, (name, outs) in enumerate(OUTS.items()):
        x, w, y0, y1 = 2.75 + 4.25 * k, 1.75, 4.55, 6.45
        words(c, x, 8.35, rf"\textbf{{{name}}}")
        rough = 0.0 if name == "C" else 0.05
        edge = [(x + w * (i / 12 - 1), y1 + rough * math.sin(2.3 * i)) for i in range(25)]
        c.path([(x - w, y0), *edge, (x + w, y0)], closed=True, color=LINE, width=1.1, fill=tint(RESIN, 0.5), layer=BACK)
        for i, out in enumerate(outs):
            u = x - w + 0.3 + 0.58 * i
            if out is None:
                deep = 0.95 if name == "A" else 0.4
                rect(c, u - 0.1, y1 - deep, u + 0.1, y1 + 0.1, colour="#ffffff", width=0.1, fill="#ffffff", layer=FILL)
                c.path([(u - 0.1, y1), (u - 0.1, y1 - deep), (u + 0.1, y1 - deep), (u + 0.1, y1)], color=LINE, width=0.9)
                thread(c, u, y0, u, y1 - deep - 0.04, wide=0.2)
            else:
                thread(c, u, y0, u, y1 + out, wide=0.2)
            if name == "A" and i in (0, 2, 3, 5):
                c.polygon([(u + 0.16 + 0.07 * math.cos(math.pi * t / 12), y0 + 0.75 + 0.17 * (i % 3) + 0.2 * math.sin(math.pi * t / 12)) for t in range(24)], fill="#ffffff", color=GREY, width=0.9, layer=FILL)
        box = (x - w, 1.15, x + w, 3.75)
        rect(c, *box, colour=LINE, width=1.1, fill=tint(RESIN, 0.5), layer=BACK)
        n = 0
        for j in range(4):
            for i in range(6):
                u, v = x - w + 0.3 + 0.58 * i + (0.08 if j % 2 else -0.05), 1.15 + 0.34 + 0.64 * j
                hole = {"A": (i * 5 + j * 3) % 8 < 3, "B": (i * 5 + j * 3) % 8 == 1, "C": False}[name]
                if name == "A" and (i + 2 * j) % 4 == 0:
                    c.circle((u + 0.17, v + 0.1), 0.12, fill="#ffffff", color=GREY, width=0.9, layer=BACK)
                c.circle((u, v), 0.17, fill="#1f2937" if hole else tint(FIBRE, 0.4), color=LINE if hole else FIBRE, width=0.9, layer=FILL)
                n += 1
    words(c, 0.85, 5.5, ["from", "the", "side"], pos="left", colour="mutedtext")
    words(c, 0.85, 2.45, ["from", "above"], pos="left", colour="mutedtext")
    c.circle((1.2, 0.5), 0.17, fill="#1f2937", color=LINE, width=0.9)
    words(c, 1.5, 0.5, "empty hole", pos="right", colour="mutedtext")
    c.circle((4.0, 0.5), 0.17, fill=tint(FIBRE, 0.4), color=FIBRE, width=0.9)
    words(c, 4.3, 0.5, "end of a thread", pos="right", colour="mutedtext")
    c.circle((7.5, 0.5), 0.12, fill="#ffffff", color=GREY, width=0.9)
    words(c, 7.75, 0.5, "bubble", pos="right", colour="mutedtext")
    says(c, 13.35, 0.3, "drawn")
