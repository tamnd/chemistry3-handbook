"""A3, Chapter 5, fig:glw-history. Herschel and Stokes, from a blue surface to the word fluorescence."""

from _a3_05 import BACK, FULL, GLASS, GLOW, LAMP, page, rect, words

from chb.figlib import figure


@figure("a3-05-history-shimmer", size=(FULL, 3.4), kind="story",
        alt="Three pictures in a row with the years under them. First, 1845: a glass of clear liquid with light from above "
            "and a thin blue layer at its surface. Second, 1845: the light that has passed the first glass falls on a second "
            "one, and there is no blue layer. Third, 1852: a glass tube stands behind the violet end of a band of colours, "
            "where the eye sees nothing, and it shines blue.")
def fig(c):
    page(c, FULL, 3.4)
    def glass(x, y, w, h, blue):
        rect(c, x, y, x + w, y + h - 0.35, color=None, fill="#F1F7FB", k=0, layer=BACK)
        if blue:
            for i in range(8):
                z = y + h - 0.35 - 0.07 * i
                rect(c, x, z - 0.075, x + w, z, color=None, fill=GLOW, k=0.15 + 0.1 * i, layer=BACK)
        c.path([(x, y + h), (x, y), (x + w, y), (x + w, y + h)], color=GLASS, width=1.5)
        c.segment((x, y + h - 0.35), (x + w, y + h - 0.35), color=GLASS, width=0.7)

    glass(0.8, 3.3, 2.2, 2.4, True)
    for x in (1.3, 1.9, 2.5):
        c.arrow((x, 7.6), (x, 5.95), color=LAMP, width=1.3)
    glass(5.2, 5.0, 1.9, 1.5, True)
    glass(5.2, 3.0, 1.9, 1.5, False)
    for x in (5.65, 6.15, 6.65):
        c.arrow((x, 7.6), (x, 6.75), color=LAMP, width=1.3)
        c.arrow((x, 4.95), (x, 4.35), color=LAMP, width=1.3)
    for i, ink in enumerate(("#DC2626", "#EA580C", "#EAB308", "#16A34A", "#2563EB", "#6D28D9")):
        rect(c, 9.0 + 0.42 * i, 4.2, 9.42 + 0.42 * i, 5.6, color=None, fill=ink, k=0.25, layer=BACK)
    rect(c, 11.75, 3.3, 12.25, 6.7, color=GLASS, fill=GLOW, k=0.25, width=1.5)
    words(c, 10.2, 6.1, "colours of the sun")
    c.arrow((0.3, 2.55), (13.1, 2.55), color="ink", width=1.2)
    for x, year, rows in ((1.9, "1845", ("Herschel: only the", "surface is blue")), (6.15, "1845", ("light that made it", "once cannot again")), (11.0, "1852", ("Stokes: the light is", "changed. His word:", "fluorescence"))):
        c.segment((x, 2.43), (x, 2.67), color="ink", width=1.2)
        words(c, x, 2.05, year, color=GLOW)
        words(c, x, 1.55, *rows)
