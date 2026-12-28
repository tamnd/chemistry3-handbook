import math

from _p8 import EDGE, GREY, METAL, OIL, OILEDGE, STRUT, WATER, body, page, tint
from _p8_drop import necking

from chb.figlib import BACK, FULL, MARK, figure


def card(c, x, y, w, h, lines, strong=False):
    c.rounded_rect(x - w / 2, y - h / 2, x + w / 2, y + h / 2, 0.12, color=EDGE if strong else GREY, width=1.4 if strong else 0.8,
                   fill=tint(WATER, 0.88) if strong else "white", layer=BACK)
    for n, words in enumerate(lines):
        c.text((x, y + 0.42 * ((len(lines) - 1) / 2 - n)), STRUT + words)


@figure("p8-01-summary-edge", size=(FULL, 3.4), kind="drawing",
        alt="A map. A missing neighbour leads to the price gamma of an edge, and the price leads to a pull along the edge. From there "
            "four arrows go down to small pictures: a round drop beside a flat puddle, a drop that lets go of a tube, a film that "
            "takes in heat, and a lens of oil on water.")
def summary(c):
    page(c, FULL, 3.4)
    card(c, 1.95, 7.5, 3.3, 1.1, ["a neighbour", "is missing"])
    card(c, 6.75, 7.5, 3.3, 1.1, ["an edge has", "a price $\\gamma$"], strong=True)
    card(c, 11.5, 7.5, 3.3, 1.1, ["it pulls along", "itself with $\\gamma$"])
    c.arrow((3.65, 7.5), (5.05, 7.5), width=1.2)
    c.arrow((8.45, 7.5), (9.8, 7.5), width=1.2)
    c.text((4.35, 7.6), "1.1", pos="above", color="mutedtext", gap=2)
    c.text((9.1, 7.6), "1.2", pos="above", color="mutedtext", gap=2)
    xs = (1.75, 5.1, 8.35, 11.7)
    for n, (x, start) in enumerate(zip(xs, (5.6, 6.35, 7.15, 7.9), strict=True)):
        c.arrow((start, 6.9), (x, 4.85), width=1.2)
        c.text(((start + x) / 2 + (-0.25 if n < 2 else 0.25), 5.95), f"1.{n + 3}", pos="left" if n < 2 else "right",
               color="mutedtext", gap=1)
        c.rounded_rect(x - 1.5, 1.35, x + 1.5, 4.75, 0.12, color=GREY, width=0.8)
    # round or flat
    c.segment((0.45, 2.2), (3.05, 2.2), color=METAL, width=1.2)
    c.circle((0.85, 2.45), 0.25, color=EDGE, width=1.1, fill=tint(WATER, 0.7))
    flat = [(2.15 + math.copysign(abs(math.cos(t)) ** 0.5, math.cos(t)) * 0.8, 2.52 + math.copysign(abs(math.sin(t)) ** 0.7, math.sin(t)) * 0.32)
            for t in [2 * math.pi * k / 80 for k in range(80)]]
    body(c, flat, width=1.1)
    # a drop at a tube
    k, x, top = 0.62, 5.1, 4.1
    o = necking(0.737)
    body(c, [(x + k * r, top + k * (z - 3)) for r, z in o] + [(x - k * r, top + k * (z - 3)) for r, z in reversed(o)], width=1.1)
    for s in (-1, 1):
        c.segment((x + s * k * 0.737, top), (x + s * k * 0.737, 4.6), color=GREY, width=1.6)
    # a film takes in heat
    x = 8.35
    c.path([(x - 0.75, 2.4), (x + 0.75, 2.4), (x + 0.75, 4.2), (x - 0.75, 4.2)], closed=True, color=None, fill=tint(WATER, 0.75), layer=BACK)
    c.path([(x - 0.75, 1.9), (x - 0.75, 4.2), (x + 0.75, 4.2), (x + 0.75, 1.9)], color=METAL, width=1.8)
    c.segment((x - 0.9, 2.4), (x + 0.9, 2.4), color="ink", width=1.8)
    for s in (-1, 1):
        c.arrow((x + s * 1.35, 3.3), (x + s * 0.45, 3.3), color="#C2410C", width=1.4, layer=MARK)
    # a lens of oil
    x, y = 11.7, 3.1
    c.path([(x - 1.35, 1.7), (x + 1.35, 1.7), (x + 1.35, y), (x - 1.35, y)], closed=True, color=None, fill=tint(WATER, 0.78), layer=BACK)
    c.segment((x - 1.35, y), (x + 1.35, y), color=EDGE, width=1.1, layer=BACK)
    lens = [(x + 0.9 * math.cos(t), y + (0.25 if math.sin(t) > 0 else 0.5) * math.sin(t)) for t in [math.pi * k / 40 for k in range(80)]]
    body(c, lens, OIL, OILEDGE, 0.4, 1.1)
    for x, words in zip(xs, ("round or flat", "a drop falls", "a film takes heat", "eye or film"), strict=True):
        c.text((x, 0.85), STRUT + words)
    c.text((6.75, 0.3), STRUT + "numbers: the sections", color="mutedtext")
