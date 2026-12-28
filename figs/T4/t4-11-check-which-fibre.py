"""T4, Chapter 11, fig:btx-check-which-fibre. Check question: three dyes without names."""

from _t4_11 import FULL, GREY, NITRO, f, figure, math, page, words

H = 2.1
DYE = "#C8202F"


@figure("t4-11-check-which-fibre", size=(FULL, H), kind="drawing",
        alt="Three cards. Dye 1: a bar with a hook at one end and one minus sign. Dye 2: a short bar with no charge, and the words hardly dissolves in water. Dye 3: a bar with three minus signs and no hook.")
def draw(c):
    page(c, FULL, H)
    for k, lines in enumerate((["a hook that grips", "an OH group"], ["small, no charge, hardly", "dissolves in water"], ["three charges,", "no hook"])):
        x = 2.3 + 4.5 * k
        c.rounded_rect(x - 2.1, 0.15, x + 2.1, 5.2, 0.12, color=GREY, width=0.9, fill="#ffffff")
        words(c, x, 4.7, f"dye {k + 1}")
        words(c, x, 1.1, lines, colour="mutedtext")
        y, w = 3.2, (1.0, 0.4, 1.1)[k]
        c.segment((x - w, y), (x + w, y), color=DYE, width=8.0)
        for s in (-1, 1):
            c.circle((x + s * w, y), 0.135, color=DYE, width=0.4, fill=DYE)
        for u in ((-0.7,), (), (-0.9, 0.0, 0.9))[k]:
            c.segment((x + u, y), (x + u, y - 0.55), color=DYE, width=1.2)
            c.circle((x + u, y - 0.78), 0.22, color=NITRO, width=0.9, fill="#ffffff")
            c.text((x + u, y - 0.78), "$-$", pos="center", color=NITRO, gap=0)
        if k == 0:
            c.path([(x + 1.05, y), (x + 1.45, y)] + [(x + 1.45 + 0.26 * math.sin(math.radians(a)), y + 0.26 - 0.26 * math.cos(math.radians(a))) for a in range(10, 211, 10)], width=1.8)
