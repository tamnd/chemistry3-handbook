"""O3, Chapter 6: how high pressure is made."""

from _o3_06 import FILL, GREY, IN, MARK, MODELS, RULED_OUT, lines, page, tint, words

from chb.figlib import FULL, figure


@figure("o3-06-how-high-pressure-is-made", size=(FULL, 2.2), aspect="auto", kind="apparatus",
        alt="A sketch from left to right. A pump presses on oil. The oil fills a tube and a strong vessel, and in the vessel hangs a small cell with the liquid. Light from a lamp goes through a window, the cell and a second window to a "
            "meter.")
def how_high_pressure_is_made(c):
    page(c, FULL, 2.2)
    oil = tint(MODELS["B"], 0.6)
    c.polygon([(0.9, 2.0), (3.3, 2.0), (3.3, 3.1), (0.9, 3.1)], fill=oil, color=None, layer=FILL)
    c.path([(0.5, 3.1), (3.3, 3.1), (3.3, 2.75), (6.0, 2.75)], color="ink", width=1.4)
    c.path([(0.5, 2.0), (3.3, 2.0), (3.3, 2.35), (6.0, 2.35)], color="ink", width=1.4)
    c.polygon([(3.3, 2.35), (6.05, 2.35), (6.05, 2.75), (3.3, 2.75)], fill=oil, color=None, layer=FILL)
    c.polygon([(1.1, 2.03), (1.45, 2.03), (1.45, 3.07), (1.1, 3.07)], fill=tint(GREY, 0.4), color="ink", width=0.9)
    c.arrow((0.15, 2.55), (1.05, 2.55), color=RULED_OUT, width=2.0)
    words(c, 1.9, 3.55, "the pump")
    words(c, 4.65, 3.15, "oil")
    c.polygon([(6.0, 0.95), (10.0, 0.95), (10.0, 4.15), (6.0, 4.15)], fill=tint(GREY, 0.55), color="ink", width=1.4)
    c.polygon([(6.6, 1.5), (9.4, 1.5), (9.4, 3.6), (6.6, 3.6)], fill=oil, color="ink", width=0.8)
    c.polygon([(5.98, 2.36), (6.64, 2.36), (6.64, 2.74), (5.98, 2.74)], fill=oil, color=None)
    c.polygon([(7.55, 2.0), (8.45, 2.0), (8.45, 3.1), (7.55, 3.1)], fill=tint(IN, 0.55), color="ink", width=1.0)
    for a, b in ((0.95, 1.5), (3.6, 4.15)):
        c.polygon([(7.75, a), (8.25, a), (8.25, b), (7.75, b)], fill="white", color="ink", width=0.7)
    c.arrow((8.0, 0.35), (8.0, 4.85), color="#CA8A04", width=1.6, layer=MARK)
    words(c, 8.0, 5.15, "a meter for the light")
    words(c, 8.35, 0.4, "light", "ink", "right")
    c.segment((8.5, 2.6), (10.35, 2.9), color=GREY, width=0.7)
    lines(c, 10.45, 2.9, ["the small cell", "with the liquid"], IN, "right")
    c.segment((8.3, 1.2), (10.35, 1.5), color=GREY, width=0.7)
    words(c, 10.45, 1.5, "a window", pos="right")
