from _p8_04 import ATTRACT, BACK, EDGE, FULL, GREY, HEAD, MAIN, MARK, METAL, OIL, OILEDGE, WATER, WOOD, body, figure, page, quad, tint, words

COLOURS = "real"
S = 0.21                                                     # cm of the page for each centimetre of the tray


def boat(c, x, y, s):
    """A boat from above with its stern at (x, y): 5 cm long, 3 cm wide, a point in front, a notch behind."""
    p = [(0, -1.5), (3.4, -1.5), (5, 0), (3.4, 1.5), (0, 1.5), (0, 0.3), (0.5, 0), (0, -0.3)]
    c.path([(x + s * u, y + s * v) for u, v in p], closed=True, color="ink", width=1.0, fill="white", layer=MAIN)


def specs(c, x, y, s=1.0):
    """A pair of safety glasses from the front."""
    for k in (-1, 1):
        q = x + k * 0.34 * s
        c.rounded_rect(q - 0.3 * s, y - 0.2 * s, q + 0.3 * s, y + 0.2 * s, 0.12 * s)
        c.path([(x + k * 0.64 * s, y + 0.08 * s), (x + k * 0.8 * s, y + 0.18 * s)], color="ink", width=1.4)


@figure("p8-04-lab-boat", size=(FULL, 3.55), kind="drawing",
        alt="Above, the tray from above, at least 30 centimetres long, on a towel. A paper boat with a point in front lies near the left short "
            "side. The corner of a paper strip touches the water in the notch at its stern, and a dashed arrow shows the way of the boat to "
            "the right. Beside the tray lie a sheet with a pencil mark, a ruler, a cup with the words lab, do not drink, and two pairs of "
            "safety glasses. Below, the tray from the side: an edge at least 3 centimetres high, and water 1.7 centimetres deep.")
def lab(c):
    page(c, FULL, 3.55)
    x0, x1, y0, y1 = 0.75, 0.75 + 32 * S, 3.7, 3.7 + 20 * S
    quad(c, 0.25, 3.25, x1 + 0.5, y1 + 0.45, WOOD, 0.75)
    c.rounded_rect(x0, y0, x1, y1, 0.25, color=METAL, width=1.6, fill=tint(METAL, 0.7), layer=BACK)
    c.rounded_rect(x0 + 0.16, y0 + 0.16, x1 - 0.16, y1 - 0.16, 0.18, color=EDGE, width=0.8, fill=tint(WATER, 0.75), layer=BACK)
    b, m = 2.35, (y0 + y1) / 2 + 0.25
    boat(c, b, m, S)
    c.path([(b + 0.02, m), (b - 0.38, m + 0.1), (b - 1.0, m + 0.95), (b - 0.72, m + 1.15), (b - 0.12, m + 0.32)], closed=True, color="ink", width=0.9,
           fill=tint(OIL, 0.75), layer=MARK)
    c.circle((b + 0.0, m), 0.06, fill=OILEDGE, color=None, layer=MARK)
    c.arrow((b + 1.25, m), (b + 4.2, m), color=ATTRACT, width=2.0, dash="dashed")
    words(c, b + 2.75, m + 0.35, "the boat runs", colour=ATTRACT)
    words(c, b - 0.6, m + 1.4, "strip with a trace", pos="right")
    words(c, b + 0.3, m - 0.75, "notch at the stern", colour="ink")
    c.segment((b + 0.1, m - 0.52), (b + 0.05, m - 0.12), color=GREY, width=0.7)
    words(c, x1 - 0.35, y0 + 0.42, "clean tap water", pos="left", colour=EDGE)
    # beside the tray
    q = x1 + 1.05
    quad(c, q, 6.1, q + 1.5, 8.2, WATER, 0.98, MAIN, GREY, 0.8)
    c.segment((q + 0.25, 7.75), (q + 0.75, 7.75), width=1.4)
    words(c, q + 1.7, 7.75, "sheet with the mark", pos="right")
    words(c, q + 1.7, 7.3, "of the stern", pos="right")
    k = 5.45
    quad(c, q, k - 0.18, q + 3.0, k + 0.18, OIL, 0.7, MAIN, OILEDGE, 0.8)
    for i in range(1, 15):
        c.segment((q + 0.2 * i, k + 0.18), (q + 0.2 * i, k + (0.0 if i % 5 == 0 else 0.08)), color=OILEDGE, width=0.7)
    words(c, q + 3.2, k, "ruler", pos="right")
    c.path([(q + 0.1, 3.45), (q, 4.75), (q + 1.6, 4.75), (q + 1.5, 3.45)], closed=True, color=METAL, width=1.2, fill=tint(METAL, 0.85), layer=MAIN)
    c.path([(q + 0.11, 3.47), (q + 0.1, 3.62), (q + 1.5, 3.62), (q + 1.49, 3.47)], closed=True, color=None, fill=tint(OIL, 0.3), layer=MAIN)
    words(c, q + 0.8, 4.35, "lab, do", colour=HEAD)
    words(c, q + 0.8, 3.92, "not drink", colour=HEAD)
    words(c, q + 1.8, 4.3, "a few drops of", pos="right")
    words(c, q + 1.8, 3.88, "washing-up liquid", pos="right")
    specs(c, q + 0.75, 2.85)
    specs(c, q + 2.65, 2.85)
    words(c, q + 1.75, 2.38, "one pair for each person")
    # from the side
    f = 0.75
    c.segment((0.25, f - 0.08), (x1 + 0.5, f - 0.08), color=WOOD, width=3.5)
    body(c, [(x0 + 0.08, f + 0.05), (x1 - 0.08, f + 0.05), (x1 - 0.05, f + 1.7 * 0.42), (x0 + 0.05, f + 1.7 * 0.42)], width=0.9)
    h = 3 * 0.42
    c.path([(x0 - 0.1, f + h), (x0, f), (x1, f), (x1 + 0.1, f + h)], color=METAL, width=2.2)
    w = f + 1.7 * 0.42
    c.path([(b, w + 0.04), (b + 5 * S, w + 0.04)], width=2.4)
    c.path([(b - 0.02, w + 0.03), (b - 0.55, w + 0.75), (b - 0.42, w + 0.85)], color=OILEDGE, width=2.0)
    c.arrow((x1 + 0.42, f), (x1 + 0.42, f + h), color=GREY, width=0.9, both=True)
    words(c, x1 + 0.6, f + h / 2 + 0.2, "edge at least", pos="right")
    words(c, x1 + 0.6, f + h / 2 - 0.22, "3 cm high", pos="right")
    words(c, 4.9, f + 0.36, "water about 1.7 cm deep", colour=EDGE)
    c.arrow((x0, 2.5), (x1, 2.5), color=GREY, width=0.9, both=True)
    words(c, (x0 + x1) / 2, 2.8, "at least 30 cm")
    words(c, 0.25, 0.25, "towel", pos="right", colour=WOOD)
