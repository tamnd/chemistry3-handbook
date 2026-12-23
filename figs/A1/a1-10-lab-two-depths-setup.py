"""A1, Chapter 10, fig:bee-lab-setup. The table of the home lab: two glasses with sleeves on white paper near a window."""

from _a1_10 import ANALYTE, EDGE, STRUT, TEA, W, above, glass, page, seen

from chb.figlib import FULL, figure

COLOURS = "real"
MM, FLOOR = 0.05, 1.35


@figure("a1-10-lab-two-depths-setup", size=(FULL, 3.2), aspect="auto", kind="apparatus",
        alt="From the side: two equal glasses on white paper, each with a sleeve of dark paper around it, open at the top. The left tea is 20 mm deep, the right one deeper and paler. "
            "Arrows show light that goes down through the tea and up again to an eye. At the right the two glasses from above, equally dark.")
def setup(c):
    page(c, FULL, 3.2)
    c.polygon([(0.3, 0.75), (8.6, 0.75), (8.6, 0.95), (0.3, 0.95)], fill="#C9A66B", color="#8B6B3A", width=0.6)
    c.polygon([(0.8, 0.95), (8.1, 0.95), (8.1, 1.08), (0.8, 1.08)], fill="#FFFFFF", color=EDGE, width=0.6)
    for x, mm, share, words in ((2.5, 20, 1.0, "20 mm"), (6.2, 40, 0.5, "?")):
        glass(c, x, FLOOR - 0.15, 2.2, 3.9, mm * MM, seen(TEA, 40, share))
        for s in (-1, 1):
            c.polygon([(x + s * 1.24, 1.1), (x + s * 1.4, 1.1), (x + s * 1.4, 4.9), (x + s * 1.24, 4.9)], fill="#374151", color=None)
        c.path([(x - 0.45, 6.3), (x - 0.05, 1.12), (x + 0.35, 6.3)], color="#C08A00", width=1.6, arrow="->")
        y = FLOOR - 0.15 + mm * MM / 2
        c.text((x + 0.57, y), STRUT + words, color="ink")
    c.text((4.35, 6.0), STRUT + "sleeve of")
    c.text((4.35, 5.58), STRUT + "dark paper")
    c.arrow((4.35, 5.3), (3.95, 4.3), color="muted", width=0.9)
    c.arrow((4.35, 5.3), (4.75, 4.3), color="muted", width=0.9)
    c.text((4.35, 0.35), STRUT + "white paper", color="mutedtext")
    for x in (2.85, 6.55):
        c.path([(x - 0.5, 6.75), (x - 0.2, 6.95), (x + 0.2, 6.95), (x + 0.5, 6.75), (x + 0.2, 6.55), (x - 0.2, 6.55), (x - 0.5, 6.75)], color="ink", width=1.2)
        c.circle((x, 6.75), 0.15, fill="ink", color=None)
    c.polygon([(9.55, 6.9), (13.15, 6.9), (13.15, 7.5), (9.55, 7.5)], fill="#DCEBFA", color=EDGE, width=1.0)
    c.segment((11.35, 6.9), (11.35, 7.5), color=EDGE, width=0.8)
    c.text((11.35, 6.5), STRUT + "window", color="mutedtext")
    c.polygon([(9.55, 2.6), (13.15, 2.6), (13.15, 5.4), (9.55, 5.4)], fill="#FFFFFF", color=EDGE, width=0.7)
    for x in (10.45, 12.25):
        c.circle((x, 4.0), 0.8, fill="#374151", color=None)
        above(c, x, 4.0, 0.62, seen(TEA, 40), 0.05)
    c.text((11.35, 2.1), STRUT + "from above:")
    c.text((11.35, 1.65), STRUT + "equally dark?", color=ANALYTE)
