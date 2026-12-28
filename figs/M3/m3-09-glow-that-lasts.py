"""M3, Chapter 9, fig:lum-glow. A phosphor that glows for hours: up, into the trap, out of the trap, down with light."""

from _m3_09 import CERAMIC, ELECTRON, FILL, GREEN, MARK, VIOLET, WARM, page, ray, words

from chb.figlib import FULL, figure

H = 2.75
COLOURS = "real"


@figure("m3-09-glow-that-lasts", size=(FULL, H), kind="drawing",
        alt="A filled lower band and an empty upper band with four steps from left to right. One: light lifts an electron from a level of an ion into the upper band. Two: the electron falls into a trap a little below "
            "the band. Three: it waits there, until warmth pushes it up again. Four: it falls back to an ion, and green light leaves.")
def glow(c):
    page(c, FULL, H)
    up, low, trap = 5.15, 1.75, 4.35
    for k in range(5):
        c.segment((0.7, up + 0.13 * k), (12.9, up + 0.13 * k), color="muted", width=0.8)
        c.segment((0.7, 1.0 + 0.1 * k), (12.9, 1.0 + 0.1 * k), color="ink", width=1.6)
    for x in (1.9, 11.6):
        c.segment((x - 0.5, low), (x + 0.5, low), color=GREEN, width=2.4)
        words(c, x + 0.65, low + 0.02, "ion", pos="right", gap=0, colour=GREEN)
    c.segment((5.6, trap), (8.4, trap), color=CERAMIC, width=2.4)
    c.path([(8.75, trap), (8.75, up)], color="ink", width=0.8, arrow="<->")
    words(c, 8.9, (trap + up) / 2, "0.65 eV", pos="right", gap=0)
    ray(c, [(1.9, low + 0.06), (1.9, up - 0.02)], colour=VIOLET, width=2.4)
    ray(c, [(2.2, up + 0.1), (5.2, up + 0.1), (5.95, trap + 0.14)], colour=ELECTRON, width=1.4)
    ray(c, [(7.7, trap + 0.14), (8.2, up + 0.1)], colour=WARM, width=2.0)
    ray(c, [(8.3, up + 0.1), (11.2, up + 0.1)], colour=ELECTRON, width=1.4)
    ray(c, [(11.6, up - 0.02), (11.6, low + 0.06)], colour=GREEN, width=2.4)
    for x, y in ((1.9, low), (6.05, trap), (7.0, trap), (7.65, trap)):
        c.circle((x, y + 0.1), 0.11, color="#FFFFFF", width=0.6, fill=ELECTRON, layer=MARK)
    for x, y, n, word, side in ((2.2, 3.6, "1", ["light lifts", "the electron"], "right"), (4.95, 4.1, "2", ["the trap", "catches it"], "center"),
                                (7.0, 3.35, "3", ["it waits, until", "warmth helps"], "center"), (11.3, 3.4, "4", ["it falls back,", "and light leaves"], "left")):
        words(c, x, y - 0.4 if side == "center" and n == "2" else y - 0.1, word, pos=side, gap=0)
        cx = x + 0.2 if side == "right" else x if side == "center" else x - 0.2
        top = y + (0.25 if n == "2" else 0.6)
        c.circle((cx, top), 0.2, color="ink", width=0.9, fill="#FFFFFF", layer=FILL)
        words(c, cx, top, n)
    ray(c, [(11.8, 3.1), (13.0, 3.6)], colour=GREEN, width=2.0)
    words(c, 0.75, 6.1, "upper band, empty", pos="right", gap=0, colour="mutedtext")
    words(c, 0.75, 0.6, "lower band, full", pos="right", gap=0, colour="mutedtext")
