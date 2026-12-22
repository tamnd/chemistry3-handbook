"""F2, Chapter 1, fig:rsk-stop-line. Three stops that one can hear, see or count."""

import math

from _f2_01 import HOT, STEEL, WAY, tint, words

from chb.figlib import FULL, figure


def clip(c, x, y, s=0.42, colour=STEEL):
    pts = [(0.62, 0.25), (0.62, 1.7), (0.3, 2.0), (0.0, 1.7), (0.0, 0.2), (0.45, -0.2), (0.85, 0.2), (0.85, 1.45)]
    c.path([(x + s * u, y + s * v) for u, v in pts], smooth=True, color=colour, width=1.5)


@figure("f2-01-stop-line", size=(FULL, 1.75), panels=3, kind="drawing",
        alt="Three drawings. A: a bell that rings beside a stove; plate off, then the door. B: a scale whose number changes between 5.02 and 5.31; take it off and look for the "
            "reason. C: four paper clips and an empty place for the fifth; look until it is found.")
def stop_line(a, b, d):
    for c, cap, lines in ((a, "hear", ["The bell rings:", "plate off, then the door."]), (b, "see", ["The number runs away:", "take it off, find out why."]),
                          (d, "count", ["One clip is missing:", "look until you have it."])):
        c.view(-2.15, 2.15, -1.25, 2.45)
        c.caption = cap
        words(c, 0, -0.45, lines, step=0.5)
    a.path([(-0.75, 0.55), (-0.62, 0.8), (-0.55, 1.45), (-0.3, 1.85), (0, 1.95), (0.3, 1.85), (0.55, 1.45), (0.62, 0.8), (0.75, 0.55)], closed=True, fill=tint("#C08A1E", 0.35),
           color="#C08A1E", width=1.2)
    a.circle((0, 0.42), 0.13, fill="#C08A1E", color=None)
    for r in (1.0, 1.3):
        for s in (-1, 1):
            a.path([(s * r * math.cos(math.radians(t)), 1.2 + r * math.sin(math.radians(t))) for t in range(-25, 30, 5)], color=HOT, width=1.4)
    b.rounded_rect(-1.4, 0.0, 1.4, 0.95, 0.12, fill=tint(STEEL, 0.6), width=1.0)
    b.rounded_rect(-0.8, 0.22, 0.8, 0.75, 0.05, fill="white", width=0.7)
    words(b, 0, 0.485, "5.02 g", size="small", color=HOT)
    b.polygon([(-1.2, 1.08), (1.2, 1.08), (1.2, 1.18), (-1.2, 1.18)], fill=STEEL, color=None)
    b.segment((0, 0.95), (0, 1.08), width=2.0, color=STEEL)
    b.path([(-0.6, 1.19), (0.6, 1.19), (0.25, 1.55), (-0.2, 1.6)], closed=True, fill="white", width=0.8)
    for x, v, t in ((-1.35, 2.05, "5.11"), (0.0, 2.2, "5.24"), (1.35, 2.05, "5.31")):
        words(b, x, v, t, color=tint(HOT, 0.25))
    for i in range(5):
        x = -1.75 + 0.75 * i
        if i < 4:
            clip(d, x, 0.75)
        else:
            d.rounded_rect(x - 0.14, 0.55, x + 0.52, 1.75, 0.1, color=WAY, width=1.2, dash="dashed")
            d.text((x + 0.19, 1.15), "?", color=WAY, gap=0, size="normalsize")
