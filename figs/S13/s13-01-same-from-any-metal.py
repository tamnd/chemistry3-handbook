"""S13, Chapter 1, fig:ray-any-metal. Three metals and three gases go in, and one particle comes out each time (thomson1897)."""

from _s13_01 import ELECTRON, FULL, IRON, electron, figure, page, tint


@figure("s13-01-same-from-any-metal", size=(FULL, 1.95), kind="drawing",
        alt="At the left three blocks: aluminium, iron, platinum, with balls in three shades for their atoms. From each block a small "
            "blue ball with a minus flies to the right, and all three are equal. In the middle: air, hydrogen or carbon dioxide in the "
            "tube. At the right: the same mass for each unit of charge.")
def anymetal(c):
    page(c, FULL, 1.95)
    for k, (name, r, colour) in enumerate((("aluminium", 0.19, "#9CA3AF"), ("iron", 0.19, "#7C5A44"), ("platinum", 0.19, "#4B5563"))):
        y = 4.1 - 1.55 * k
        c.text((2.0, y), name, pos="left", gap=0)
        c.rounded_rect(2.2, y - 0.6, 4.0, y + 0.6, 0.06, color="ink", width=0.7, fill=tint(IRON, 0.9))
        n = int(1.7 / (2 * r))
        m = int(1.15 / (2 * r))
        for i in range(n):
            for j in range(m):
                c.circle((3.1 + 2 * r * (i - (n - 1) / 2), y + 2 * r * (j - (m - 1) / 2)), 0.95 * r, color="ink", width=0.4, fill=tint(colour, 0.35))
        c.arrow((4.15, y), (8.2, y), color=ELECTRON, width=1.2)
        electron(c, 8.55, y, 0.17)
        c.segment((8.85, y), (9.35, 2.55 + 0.3 * (1 - k)), color="muted", width=0.8)
    c.rounded_rect(5.05, 0.3, 7.35, 4.8, 0.2, color="muted", width=0.8, fill="white")
    c.text((6.2, 4.45), "in the tube", pos="center", color="mutedtext")
    for k, gas in enumerate(("air,", "hydrogen or", "carbon dioxide")):
        c.text((6.2, 3.3 - 0.5 * k), gas, pos="center")
    c.rounded_rect(9.4, 1.65, 13.1, 3.45, 0.15, color=ELECTRON, width=1.4, fill=tint(ELECTRON, 0.9))
    c.text((11.25, 2.95), "one mass", pos="center")
    c.text((11.25, 2.5), "for each unit", pos="center")
    c.text((11.25, 2.05), "of charge", pos="center")
