"""F1, Chapter 7, fig:req-rutherford-setup. The two parts of the experiment after the words of the book of 1905: a drawing without a scale."""

from chb.figlib import FULL, figure, tint

METAL, PAPER, POWDER, BRASS = "#B9BEC4", "#F1E3C2", "#D9D4C8", "#C9A227"
RED = "#B3471B"
COLOURS = "real"


def vessel(c, x0, x1, y0, y1):
    """A closed metal vessel in section, with an insulating plug in its lid at the middle."""
    m = (x0 + x1) / 2
    c.polygon([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], fill=tint(METAL, 0.35), color="ink", width=1.6)
    c.polygon([(m - 0.45, y1 - 0.3), (m + 0.45, y1 - 0.3), (m + 0.45, y1 + 0.35), (m - 0.45, y1 + 0.35)], fill="white", color="ink", width=0.8)
    return m


def rod(c, x, low, high):
    c.polygon([(x - 0.17, low), (x + 0.17, low), (x + 0.17, high), (x - 0.17, high)], fill=BRASS, color="ink", width=0.8)


@figure("f1-07-rutherford-setup", size=(FULL, 3.1), kind="apparatus",
        alt="Left: a closed metal vessel with a layer of a thorium compound under paper at the bottom, red dots of the gas in it, and a brass rod that hangs from the lid. "
            "An arrow leads to the right: a second vessel without gas, the same rod with a thin red layer on it, a battery at the wall and an instrument at the rod.")
def rutherford_setup(c):
    m = vessel(c, 0.6, 6.6, 1.6, 8.0)
    c.polygon([(0.9, 1.75), (6.3, 1.75), (6.3, 2.35), (0.9, 2.35)], fill=POWDER, color="ink", width=0.6)
    c.polygon([(0.9, 2.35), (6.3, 2.35), (6.3, 2.5), (0.9, 2.5)], fill=PAPER, color="ink", width=0.6)
    rod(c, m, 3.4, 9.0)
    for x, y in ((1.2, 3.1), (1.9, 4.4), (1.1, 5.6), (2.3, 6.4), (1.6, 7.3), (2.7, 3.2), (2.6, 5.2), (4.4, 3.0), (5.2, 3.9), (4.6, 4.8), (5.9, 5.0),
                 (5.0, 6.0), (4.5, 6.9), (5.8, 7.2), (6.1, 3.2), (3.4, 2.9), (2.1, 7.5), (5.6, 6.5)):
        c.circle((x, y), 0.11, fill=RED, color=RED, width=0.3)
    c.text((7.0, 7.3), "the gas", pos="right", gap=0, color=RED)
    c.helper((6.95, 7.3), (5.95, 7.2))
    c.text((7.0, 2.05), "thorium compound", pos="right", gap=0)
    c.text((7.0, 1.3), "under paper", pos="right", gap=0)
    c.text((m, 9.2), "brass rod", pos="above", gap=0)
    c.arrow((8.0, 4.9), (11.4, 4.9), color="ink", width=1.4)
    c.text((9.7, 5.2), "after 10 minutes", pos="above", gap=0)
    n = vessel(c, 12.4, 18.4, 1.6, 8.0)
    rod(c, n, 2.8, 9.0)
    for s in (-1, 1):
        c.segment((n + 0.27 * s, 2.8), (n + 0.27 * s, 7.4), color=RED, width=1.8)
    c.text((n + 0.6, 4.2), "deposit", pos="right", gap=0, color=RED)
    # the instrument at the rod, the battery at the wall
    c.path([(n, 9.0), (n, 9.5), (17.1, 9.5)], width=1.0)
    c.circle((17.7, 9.5), 0.6, fill="white", color="ink", width=1.0)
    c.segment((17.5, 9.15), (17.95, 9.87), color=RED, width=1.1)
    c.text((18.5, 9.5), "current", pos="right", gap=0)
    c.path([(18.4, 3.4), (19.6, 3.4), (19.6, 2.6)], width=1.0)
    c.segment((19.15, 2.6), (20.05, 2.6), width=1.0)
    c.segment((19.35, 2.25), (19.85, 2.25), width=2.2)
    c.segment((19.6, 2.25), (19.6, 1.5), width=1.0)
    for i, w in enumerate((0.5, 0.32, 0.15)):
        c.segment((19.6 - w, 1.5 - 0.17 * i), (19.6 + w, 1.5 - 0.17 * i), width=1.0)
    c.text((19.6, 3.6), "battery", pos="above", gap=0)
    c.view(0.0, 21.0, 0.9, 10.4)
