"""P4, Chapter 7, fig:hit-story. Max Trautz in 1916 and William Lewis in 1918, on one line of years."""

from _p4_07 import FULL, INK, MODEL, ONE, SMALL, WARM, card, label, lines, page, tint

from chb.figlib import figure

H = 2.3


@figure("p4-07-story-of-trautz-and-lewis", size=(FULL, H), kind="story",
        alt="A line of years from 1914 to 1919 with the First World War marked from 1914 to 1918. Card 1916: Max Trautz, The law of the speed of reactions "
            "and of the balances in gases, in a German journal. Card 1918: William Lewis, Studies in catalysis, part nine, in an English journal.")
def story_of_trautz_and_lewis(c):
    page(c, FULL, H)
    x0, k = 1.0, 2.35
    c.arrow((0.4, 1.0), (13.1, 1.0), width=0.8)
    c.polygon([(x0 + k * 0.58, 0.88), (x0 + k * 4.86, 0.88), (x0 + k * 4.86, 1.12), (x0 + k * 0.58, 1.12)], color=None, fill=tint(WARM, 0.6))
    for i in range(6):
        c.tick((x0 + k * i, 1.0), (0, -1))
        label(c, x0 + k * i, 0.9, str(1914 + i), "ink", "below", 4)
    label(c, x0 + k * 3.45, 1.4, "First World War", WARM, "center")
    for x, w, year, who, what, where, col in ((3.35, 3.05, 2, "1916: Max Trautz", ("The law of the speed of reactions", "and of the balances in gases"), "in German", ONE),
                                              (10.1, 3.05, 4, "1918: William Lewis", ("Studies in catalysis, part nine:", "constants computed for gases"), "in English", MODEL)):
        card(c, x - w, 2.4, x + w, 5.5, color=col, fill=tint(col, 0.94))
        c.segment((x0 + k * year, 1.12), (x0 + k * year, 2.4), color=col, width=1.0)
        label(c, x, 5.05, who, col, "center", size="")
        lines(c, x, 4.3, *what, pos="center", color=INK, size=SMALL)
        label(c, x, 2.95, where, "muted", "center")
