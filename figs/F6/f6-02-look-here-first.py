"""F6, Chapter 2, fig:alc-look-first. The water bath: the fire touches the large vessel only."""

from _f6_02 import FULL, GLASS, GREY, SLIP, WATER, figure, flames, glass, page, say, tint, today


@figure("f6-02-look-here-first", size=(FULL, 2.35), aspect="auto", kind="drawing",
        alt="A small vessel stands on a support in a larger vessel with water. Flames touch only the bottom of the large vessel. Labels: the fire touches only the large vessel; the water boils at about "
            "100 degrees and gets no hotter; the wall of the small vessel gets no hotter than the water.")
def bath(c):
    page(c, FULL, 2.35)
    flames(c, 1.5, 4.7, 0.25, 0.95, 5)
    c.segment((0.6, 1.25), (5.6, 1.25), color=GLASS, width=2.2)
    glass(c, 3.1, 1.36, 4.2, 3.2, 2.1)
    for x in (2.4, 3.8):
        c.polygon([(x - 0.18, 1.36), (x + 0.18, 1.36), (x + 0.18, 1.86), (x - 0.18, 1.86)], color=GREY, fill=tint(GREY, 0.6), width=0.7)
    c.polygon([(2.05, 1.95), (4.15, 1.95), (4.15, 5.0), (2.05, 5.0)], color=None, fill="white")
    glass(c, 3.1, 1.95, 2.1, 3.0, 1.1, "#B98A2E")
    for x, y, r in ((1.35, 1.7, 0.09), (1.6, 2.3, 0.12), (1.3, 2.9, 0.1), (4.6, 1.8, 0.1), (4.85, 2.5, 0.12), (4.55, 3.05, 0.09)):
        c.circle((x, y), r, color=WATER, fill="white", width=0.8)
    x = 7.0
    for y, q, words in ((4.85, (4.2, 4.2), ["the wall of the small vessel:", "no hotter than the water"]),
                        (3.15, (4.95, 2.9), ["the water: it boils at about 100 °C", "and gets no hotter"]),
                        (1.45, (4.55, 0.75), ["the fire: it touches", "only the large vessel"])):
        c.segment((x - 0.15, y - 0.2), q, color=GREY, width=0.8)
        c.circle(q, 0.05, color=GREY, fill=GREY, width=0.3)
        say(c, x, y, words, pos="right", color=SLIP if y < 2 else "ink")
