"""P3, Chapter 3, fig:tab-check-flame. Three burners with the same gas."""

from _p3_03 import COLD, STEEL, STOCK, WATER, flame, page, rect, tint, words

from chb.figlib import FULL, figure


def burner(c, x):
    rect(c, x - 0.26, 1.1, x + 0.26, 2.9, tint(STOCK, 0.6), "ink", 1.0)
    rect(c, x - 0.75, 0.95, x + 0.75, 1.15, tint(STOCK, 0.45), "ink", 1.0)
    c.path([(x - 1.75, 1.45), (x - 0.26, 1.45)], color="ink", width=2.6)


@figure("p3-03-check-flame", size=(FULL, 2.5), aspect="auto", kind="apparatus",
        alt="Three burners that get the same methane. A burns with air. B burns with oxygen from a bottle. C burns with air under a pot of cold water.")
def three(c):
    page(c, FULL, 2.5)
    for x, name, mix in ((2.3, "A", "with air"), (6.75, "B", "with oxygen"), (11.2, "C", "with air, cold pot")):
        burner(c, x)
        flame(c, x, 2.9, 1.35, COLD, "#BFDBFE")
        words(c, x - 1.6, 5.7, name, STOCK, size="large")
        words(c, x, 0.4, mix)
        if name == "A":
            words(c, x - 1.35, 1.85, "methane", "mutedtext", size="footnotesize")
    x = 11.2
    c.path([(x - 1.2, 5.6), (x - 1.2, 4.35), (x + 1.2, 4.35), (x + 1.2, 5.6)], closed=True, fill=WATER, color=None)
    c.path([(x - 1.2, 6.0), (x - 1.2, 4.35), (x + 1.2, 4.35), (x + 1.2, 6.0)], color="ink", width=2.2)
    words(c, x, 5.0, "cold water", size="footnotesize")
    for d in (-1.15, 1.15):
        c.segment((x + d, 4.3), (x + 1.25 * d, 0.95), color="ink", width=1.4)
    x = 6.75
    c.rounded_rect(x + 1.15, 1.0, x + 1.75, 3.0, 0.25, color="ink", width=1.0, fill=STEEL)
    rect(c, x + 1.36, 3.0, x + 1.54, 3.2, tint(STOCK, 0.4), "ink", 0.8)
    c.path([(x + 1.45, 3.2), (x + 1.45, 3.45), (x + 0.7, 3.45), (x + 0.7, 2.2), (x + 0.26, 2.2)], color="ink", width=1.4)
    c.text((x + 1.45, 2.0), r"$\mathrm{O_2}$", gap=0)
