"""F4, Chapter 2, fig:sym-three-views. Quartz sand: grains, a net of silicon and oxygen without an end, and the formula SiO2."""

import math

from chb.figlib import FULL, figure
from chb.figlib import chem as ch
from chb.figlib import elements as el

COLOURS = "real"
SAND = "#D9C39A"


@figure("f4-02-three-views-sand", size=(FULL, 2.4), panels=3, kind="three-views",
        alt="Three views of quartz sand. What you see: a heap of pale grains. What the particles do: a net in which each silicon atom has "
            "four oxygen neighbours and each oxygen two silicon neighbours, drawn flat, and it goes on at all sides. What the symbols "
            "say: SiO2, one silicon for each two oxygens.")
def three_views_sand(see, do, symbols):
    ch.three_views(see, do, symbols, height=9.4)
    see.curve([(5 + 0.37 * u, 2.6 + 3.5 * (0.5 + 0.5 * math.cos(math.pi * u / 10)) ** 0.8) for u in range(-10, 11)], color=SAND, width=1.0, fill=SAND,
              closed=True)
    for k in range(70):
        u = -1 + 2 * ((k * 29) % 70) / 69
        v = ((k * 13) % 23) / 22
        x, y = 5 + 3.4 * u, 2.65 + v * 3.1 * (0.5 + 0.5 * math.cos(math.pi * u)) ** 0.8
        see.circle((x, y), 0.13, n=16, fill=("#F4E9D2", "#C6A873", "#E7D4AE")[k % 3], color="#8A7347", width=0.3)
    see.segment((0.7, 2.5), (9.3, 2.5), width=1.2)
    see.text((5, 1.4), "quartz sand", pos="center", color="mutedtext")
    step, si, ox = 2.7, 0, 0
    at = [1.9, 1.9 + step, 1.9 + 2 * step]
    for a in at:
        do.segment((0.25, a), (8.75, a), width=1.3)
        do.segment((a, 0.25), (a, 9.15), width=1.3)
    for x in at:
        for y in at:
            for dx, dy in ((step / 2, 0), (0, step / 2)):
                el.atom(do, (x + dx, y + dy), "O", r=0.48, size="scriptsize")
                ox += 1
            el.atom(do, (x, y), "Si", r=0.66, size="scriptsize")
            si += 1
    for a in at:                                  # the oxygens at the left and the lower side belong to the next silicon
        el.atom(do, (at[0] - step / 2, a), "O", r=0.48, size="scriptsize")
        el.atom(do, (a, at[0] - step / 2), "O", r=0.48, size="scriptsize")
    assert ox == 2 * si
    symbols.label((5, 7.2), ch.tex("SiO2", "s"), pos="center")
    symbols.label((5, 5.2), r"1\ \mathrm{Si}\ \text{for each}\ 2\ \mathrm{O}", pos="center")
    symbols.text((5, 3.4), "a ratio: in the net", pos="center", color="mutedtext")
    symbols.text((5, 2.5), "there is no molecule", pos="center", color="mutedtext")
