"""E4, Chapter 12: the three figures of the problems, and the summary."""

import math
import random

from _e4_01 import (
    BACK,
    FILL,
    GREY,
    LINE,
    MAIN,
    MARK,
    MELT,
    arrow,
    card,
    lead,
    left,
    page,
    rect,
    says,
    tint,
    words,
)
from _e4_vei import (
    BRINE,
    DARK,
    GOLDEN,
    GRANITE,
    NINE,
    QUARTZ,
    RUST,
    STONE,
    WITH,
    area,
    crack,
    spread,
)
from chb.figlib import FULL, figure

BLENDE = "#5B4636"                                  # sphalerite, dark brown


@figure("e4-12-problem-a-slice-of-a-chimney", size=(FULL, 2.8), aspect="auto", kind="drawing",
        alt="A round slice with a scale from its middle outwards. The channel has a radius of 2.0 cm. A golden ring goes to 2.6 cm, a dark brown ring to 3.5 cm, and a white ring to 4.0 cm. Outside is sea water.")
def slice_figure(c):
    """E4, Chapter 12, fig:vei-problem-slice."""
    page(c, FULL, 2.8)
    x, y, s = 3.6, 3.75, 0.72
    rect(c, 0.3, 0.6, 6.9, 6.9, colour=GREY, width=0.7, fill=tint(BRINE, 0.75), layer=BACK)
    rings = ((4.0, QUARTZ, 0.88, "white ring", "3.5 to 4.0 cm"), (3.5, BLENDE, 0.45, "dark ring", "2.6 to 3.5 cm"), (2.6, GOLDEN, 0.35, "golden ring", "2.0 to 2.6 cm"), (2.0, MELT, 0.62, "open channel", "up to 2.0 cm"))
    for k, (r, colour, share, name, how) in enumerate(rings):
        c.circle((x, y), s * r, fill=tint(colour, share), color=colour, width=0.9, layer=FILL)
        ty = 6.25 - 1.0 * k
        at = s * (r - (0.25, 0.45, 0.3, 0.9)[k])
        t = (0.98, 0.66, 0.35, 0.15)[k]
        lead(c, (x + at * math.cos(t), y + at * math.sin(t)), (7.75, ty))
        left(c, 7.85, ty, name)
        left(c, 10.35, ty, how)
    c.segment((x, y - 0.9), (x, y + 0.06), color=LINE, width=1.0, layer=MARK)
    c.path([(x, y - 0.75), (x + 2.0 * s, y - 0.75)], arrow="<->", color=LINE, width=1.2, layer=MARK)
    words(c, x + 0.05, y - 1.05, "2.0 cm")
    left(c, 7.85, 1.9, "outside: sea water, 2 °C")
    says(c, 13.35, 0.35, "invented")


@figure("e4-12-problem-tonnes-and-times", size=(FULL, 3.5), aspect="auto", kind="graph",
        alt="A graph with two axes in powers of ten: times the crust from 1 to 100,000 and tonnes of ore from 1000 to 1 billion. Nine points: iron 9 times and 165 million tonnes, copper 80 and 144 million, zinc 400 and 1.5 million, gold in limestone 650 and 5.1 million, lead 1720 and 5.4 million, gold in veins 1725 and 300,000, tungsten 3500 and 1 million, tin 6350 and 240,000, mercury 43,750 and 9500. Three straight lines go down to the right for 0.1, 1 and 10 billion tonnes of rock.")
def tonnes(c):
    """E4, Chapter 12, fig:vei-problem-tonnes."""
    page(c, FULL, 3.5)
    x0, x1, y0, y1 = 2.0, 11.6, 1.6, 7.9

    def at(f, m):
        return x0 + (x1 - x0) * math.log10(f) / 5, y0 + (y1 - y0) * (math.log10(m) - 3) / 6

    for k in range(6):
        x, _ = at(10**k, 1e3)
        c.segment((x, y0), (x, y1), color="light", width=0.6, layer=BACK)
        words(c, x, y0 - 0.32, ("1", "10", "100", "1000", "10,000", "100,000")[k])
    for k in range(3, 10):
        _, y = at(1, 10**k)
        c.segment((x0, y), (x1, y), color="light", width=0.6, layer=BACK)
        words(c, x0 - 0.1, y, {3: "1000", 4: "10,000", 5: "100,000", 6: "1 million", 7: "10 million", 8: "100 million", 9: "1 billion"}[k], pos="left", gap=1)
    c.path([(x0, y0), (x1, y0)], color="ink", width=1.0)
    c.path([(x0, y0), (x0, y1)], color="ink", width=1.0)
    words(c, (x0 + x1) / 2, y0 - 0.8, "times the crust", colour="mutedtext")
    left(c, 0.3, y1 + 0.5, "tonnes of ore", colour="mutedtext")
    for rock, name in ((1e8, "0.1"), (1e9, "1"), (1e10, "10")):
        lo, hi = max(1.0, rock / 1e9), min(1e5, rock / 1e3)
        c.path([at(lo, rock / lo), at(hi, rock / hi)], color=GREY, width=1.1, dash="dashed", layer=BACK)
        x, y = at(hi, rock / hi)
        left(c, x + 0.12, y, name + " billion t")
    left(c, x1 + 0.12, at(1e5, 1e5)[1] + 0.55, ["rock", "searched:"], colour="mutedtext")
    side = {"iron": (0.2, 0.15), "copper": (0.2, 0.2), "zinc": (-0.2, -0.2), "gold in limestone": (-0.2, 0.12), "lead": (0.2, 0.2), "gold in veins": (-0.2, -0.15), "tungsten": (0.2, 0.15), "tin": (0.2, 0.15), "mercury": (-0.2, -0.15)}
    for name, _, f, m, w in NINE:
        x, y = at(f, m)
        c.polygon([(x - 0.09, y - 0.09), (x + 0.09, y - 0.09), (x + 0.09, y + 0.09), (x - 0.09, y + 0.09)], fill=WITH[w], color=WITH[w], width=0.6, layer=MARK)
        dx, dy = side[name]
        wide = 0.1 + 0.16 * len(name)
        rect(c, min(x + dx, x + dx + math.copysign(wide, dx)), y + dy - 0.19, max(x + dx, x + dx + math.copysign(wide, dx)), y + dy + 0.19, colour=None, width=0, fill="#ffffff", layer=FILL)
        words(c, x + dx, y + dy, name, pos="right" if dx > 0 else "left", gap=0)
    says(c, 13.35, 0.3, "computed from data/E4/ore-grades")


@figure("e4-12-problem-a-cut-through-a-district", size=(FULL, 3.4), aspect="auto", kind="drawing",
        alt="A cut through an invented land. A: a dark body of rock with three black layers near its bottom. B: a net of veins around the head of a frozen finger of melt, its top 500 m deep. C: limestone that touches the granite of the finger. D: an old hot spring with a white crust at the surface. E: a dark layer at 150 m below brown rock, above B.")
def district(c):
    """E4, Chapter 12, fig:vei-problem-district."""
    page(c, FULL, 3.4)
    x0, x1, y0, top = 0.3, 13.2, 0.95, 7.35
    rect(c, x0, y0, x1, top, colour=None, width=0, fill=tint(STONE, 0.72), layer=BACK)
    c.segment((x0, top), (x1, top), color=STONE, width=1.4)
    body = [(0.8, 3.3), (0.95, 1.7), (1.7, 1.25), (3.0, 1.25), (3.8, 1.7), (3.95, 3.3), (3.0, 3.75), (1.6, 3.75)]
    area(c, body, DARK, 0.55, width=1.0)
    for y, a, b in ((1.55, 1.22, 3.5), (1.9, 0.98, 3.76), (2.25, 0.95, 3.8)):
        rect(c, a, y - 0.06, b, y + 0.06, colour=DARK, width=0.3, fill=DARK, layer=MAIN)
    finger = [(5.7, y0), (5.85, 2.4), (6.0, 3.6), (6.3, 4.35), (6.75, 4.6), (7.2, 4.35), (7.5, 3.6), (7.65, 2.4), (7.8, y0)]
    area(c, finger, GRANITE, 0.45, width=1.0)
    lime = [(7.6, 2.55), (7.52, 3.5), (9.9, 3.75), (12.6, 3.6), (12.6, 2.75), (9.9, 2.75)]
    area(c, lime, BRINE, 0.75, width=0.9)
    for x in (8.4, 9.4, 10.4, 11.4, 12.2):
        c.segment((x, 2.72), (x, 3.62), color=BRINE, width=0.5, layer=MAIN)
    area(c, [(7.62, 2.6), (7.52, 3.48), (8.05, 3.52), (8.1, 2.62)], GOLDEN, 0.3, width=0.7)
    rng = random.Random(6)
    for i, (u, v) in enumerate(spread(64)):
        t = math.pi * (-0.05 + 1.1 * u)
        f = 0.75 + 0.75 * v
        x, y = 6.75 + 1.0 * f * math.cos(t), 4.0 + 0.72 * f * math.sin(t)
        a = t + (0.5, -0.7, 1.3)[i % 3]
        k = rng.uniform(0.12, 0.2)
        c.segment((x - k * math.cos(a), y - k * math.sin(a)), (x + k * math.cos(a), y + k * math.sin(a)), color="#FFFFFF" if f < 1.1 else GREY, width=1.0, layer=MAIN)
    area(c, [(5.1, 6.5), (8.4, 6.5), (8.4, top), (5.1, top)], RUST, 0.55, width=0.7)
    area(c, [(5.1, 6.15), (8.4, 6.15), (8.4, 6.5), (5.1, 6.5)], DARK, 0.18, width=0.7)
    c.path(crack((11.8, 4.1), (12.0, top), 0.1), color=BRINE, width=2.2, layer=MAIN)
    area(c, [(11.2, top), (11.55, top + 0.2), (12.0, top + 0.27), (12.45, top + 0.2), (12.8, top)], QUARTZ, 0.85, width=0.9)
    for name, x, y in (("A", 2.4, 3.05), ("B", 6.75, 5.0), ("C", 7.85, 3.05), ("D", 12.0, 6.75), ("E", 5.45, 6.32)):
        c.circle((x, y), 0.25, fill="#ffffff", color=LINE, width=1.2, layer=MARK)
        words(c, x, y, name)
    words(c, 2.4, 4.35, ["old dark body", "with black layers"])
    left(c, 8.4, 4.6, "net of veins")
    words(c, 6.75, 2.2, "granite")
    words(c, 10.5, 2.3, "limestone, changed at C")
    left(c, 8.6, 6.32, "dark layer")
    words(c, 6.75, 6.93, "brown rock")
    words(c, 13.2, 8.1, "old hot spring, white crust", pos="left", gap=0)
    c.path([(4.55, top), (4.55, 6.32)], arrow="<->", color=LINE, width=0.9, layer=MARK)
    left(c, 3.45, 6.8, "150 m")
    c.path([(10.3, top), (10.3, 5.08)], arrow="<->", color=LINE, width=0.9, layer=MARK)
    c.segment((7.3, 5.08), (10.4, 5.08), color=GREY, width=0.6, dash="dashed", layer=MARK)
    left(c, 10.45, 5.7, "500 m")
    says(c, 13.35, 0.4, "invented, not to scale")


@figure("e4-12-summary-collect-and-drop", size=(FULL, 2.9), aspect="auto", kind="story",
        alt="Three cards. Melt: takes what fits its crystals and drops, and what fits none; it drops the metal when crystals grow, when sulfide parts, when the last water leaves. Hot salt water: takes copper with chloride and gold with sulfur; drops it when it cools, mixes, meets sulfur, loses its acid, or boils. Rain: takes all that dissolves in air and water; drops it at the water table, or leaves the rest behind.")
def summary(c):
    """E4, Chapter 12, fig:vei-summary."""
    page(c, FULL, 2.9)
    cards = (("melt", MELT, ["collects what its", "first crystals want", "or what none wants"], ["crystals gather", "sulfide parts", "the last water leaves"]),
             ("hot salt water", BRINE, ["holds copper with", "chloride and gold", "with sulfur"], ["it cools or mixes", "sulfur comes, acid goes", "it boils"]),
             ("rain", RUST, ["takes nearly all", "or carries copper", "a little way down"], ["the rest stays behind", "no air at the water table", "sorted by weight"]))
    for k, (head, colour, takes, falls) in enumerate(cards):
        x0 = 0.1 + 4.5 * k
        xm = x0 + 2.125
        card(c, x0, 0.95, x0 + 4.25, 7.0, head, colour=colour, share=0.93)
        words(c, xm, 5.45, takes, line=0.45)
        arrow(c, (xm, 4.6), (xm, 3.95), colour=colour, width=2.2)
        words(c, xm, 3.55, "the metal falls when" if k < 2 else "ore, because", colour="mutedtext")
        words(c, xm, 2.2, falls, line=0.5)
    says(c, 13.35, 0.4, "drawn; the chapter on one page")
