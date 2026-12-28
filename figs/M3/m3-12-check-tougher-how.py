"""M3, Chapter 12, section 5. Check: three changes to one part."""

# names
from _m3 import LINE, PULL, page, rect, says, words
from _m3_12 import FIBRE, RESIN, thread

from chb.figlib import BACK, FILL, FULL, figure, tint
# end

H = 3.0


@figure("m3-12-check-tougher-how", size=(FULL, H), aspect="auto", kind="drawing",
        alt="Three small stacks of two sheets with level threads. Way 1: stiffer threads, drawn darker and with nothing else changed. Way 2: a few short threads stand upright between the two sheets. Way 3: each thread has a thin coat that lets it slip.")
def tougher(c):
    page(c, FULL, H)
    for k, (t, note) in enumerate((("1", ["stiffer threads,", "all else the same"]), ("2", ["a few upright threads", "between the sheets"]), ("3", ["a coat that lets", "the threads slip"]))):
        x, w = 2.35 + 4.35 * k, 1.75
        words(c, x, 7.0, rf"\textbf{{{t}}}")
        y0, h, gap = 2.45, 1.55, 0.75 if k == 1 else 0.12
        full = 2 * h + gap
        y0 = 4.35 - full / 2
        rect(c, x - w, y0, x + w, y0 + full, colour=LINE, width=1.1, fill=tint(RESIN, 0.55), layer=BACK)
        for s in (0, 1):
            for i in range(4):
                v = y0 + s * (h + gap) + h * (i + 0.5) / 4
                if k == 2:
                    rect(c, x - w, v - 0.13, x + w, v + 0.13, colour=PULL, width=0.6, fill=tint(PULL, 0.6), layer=FILL)
                thread(c, x - w, v, x + w, v, wide=0.15, colour="#111827" if k == 0 else FIBRE, share=0.05 if k == 0 else 0.35)
        if k == 1:
            for i in range(10):
                u = x - w + 0.2 + 0.345 * i
                c.segment((u, y0 + h - 0.08), (u + 0.04, y0 + h + gap + 0.08), color=PULL, width=1.8)
        words(c, x, 1.55, note[0])
        words(c, x, 1.13, note[1])
    says(c, 13.35, 0.3, "drawn, not to scale")
