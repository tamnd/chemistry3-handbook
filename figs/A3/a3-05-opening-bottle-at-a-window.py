"""A3, Chapter 5, fig:glw-opening. Water and tonic water at a window, from above and from the side."""

from _a3_05 import BACK, BEHIND, FULL, GLASS, GLOW, LAMP, blend, bottle, page, rect, sqrt, words

from chb.figlib import figure


@figure("a3-05-opening-bottle-at-a-window", size=(FULL, 3.4), kind="drawing",
        alt="Two columns, one for each closed bottle. Upper row, seen from above: a window on the left and a round bottle, "
            "with daylight coming from the left. Lower row, the same bottles from the side against something dark. The bottle "
            "with water is clear in both. The bottle with tonic water has a blue edge on the side of the window, and the blue "
            "fades within a few millimetres.")
def fig(c):
    page(c, FULL, 3.4)
    for x, name, a in ((3.6, "water", 0), (10.4, "tonic water", 4.0)):
        rect(c, x - 2.75, 5.55, x - 2.5, 8.15, color=GLASS, fill="#CFE8F7", k=0.2)
        for y in (6.2, 6.85, 7.5):
            c.arrow((x - 2.35, y), (x - 0.95, y), color=LAMP, width=1.0)
        y, r = 6.85, 0.8
        if a:
            for i in range(30):
                u = -r + 2 * r * i / 40
                h, h1 = sqrt(max(0, r * r - u * u)), sqrt(max(0, r * r - (u + r / 20) ** 2))
                k = 0.9 * 10 ** (-a * i / 40)
                c.path([(x + u, y - h), (x + u + r / 20 + 0.01, y - h1), (x + u + r / 20 + 0.01, y + h1), (x + u, y + h)], closed=True, color=None, fill=blend(GLOW, "#FFFFFF", 0.85 * k), layer=BACK)
        c.circle((x, y), r, color=GLASS, width=1.6)
        c.circle((x, y), 0.3, color=GLASS, width=0.8)
        words(c, x + 1.0, y, "from above", pos="right", color="mutedtext")
        rect(c, x - 1.35, 0.95, x + 1.35, 4.95, color=None, fill="#334155", k=0.55, layer=BACK)
        rect(c, x - 0.62, 1.0, x + 0.62, 3.12, color=None, fill=BEHIND, k=0, layer=BACK)
        bottle(c, x, 1.0, 0.85, a)
        c.segment((x - 2.75, 0.95), (x + 1.35, 0.95), color="ink", width=1.4)
        for y in (1.6, 2.3, 3.0):
            c.arrow((x - 2.35, y), (x - 0.75, y), color=LAMP, width=1.0)
        words(c, x + 1.5, 3.0, "from", "the side", pos="right", color="mutedtext")
        words(c, x, 0.45, name)
    words(c, 0.3, 5.2, "daylight from the window", pos="right", color=LAMP)
