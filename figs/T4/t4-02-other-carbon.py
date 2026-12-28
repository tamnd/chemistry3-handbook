"""T4, Chapter 2, fig:fed-other-carbon. Three other places to take carbon from, and what each of them needs."""

from _t4_02 import FILL, FULL, MASS, arrow, ball, bottle, box, figure, page, tint, words


@figure("t4-02-other-carbon", size=(FULL, 2.95), kind="drawing",
        alt="Three boxes: plants, waste plastic, and carbon dioxide with hydrogen. Under each stands what it needs: land and fertilizer; collecting, sorting and heat; very much electricity without coal. All three "
            "lead to the same seven carriers.")
def views(c):
    page(c, FULL, 2.95)
    for k, (name, low) in enumerate((("plants", ["needs land, water", "and fertilizer"]), ("waste plastic", ["needs collecting,", "sorting and heat"]), ("carbon dioxide", ["needs hydrogen, and for", "it much electricity"]))):
        x = 0.2 + 4.5 * k
        box(c, x, 3.0, x + 4.2, 6.9)
        words(c, x + 2.1, 6.45, name)
        words(c, x + 2.1, 3.65, low, colour="mutedtext")
        arrow(c, [(x + 2.1, 3.0), (6.8 + 1.6 * (k - 1), 1.75)])
    c.segment((2.3, 4.4), (2.3, 5.3), color="#7C4A2D", width=4)
    c.path([(1.6, 5.0), (3.0, 5.0), (2.3, 6.15)], closed=True, color="#2F7D32", width=1.1, fill=tint("#2F7D32", 0.6), layer=FILL)
    bottle(c, 6.3, 4.45, 1.5)
    bottle(c, 7.0, 4.45, 1.2, colour="#6B7280")
    x, y = 11.3, 5.25
    for s in (-1, 1):
        for e in (-0.06, 0.06):
            c.segment((x, y + e), (x + s * 0.62, y + e), color="ink", width=0.9)
        ball(c, x + s * 0.62, y, 0.2, colour="#B91C1C")
    ball(c, x, y, 0.21)
    c.rounded_rect(3.6, 0.6, 10.0, 1.7, 0.1, color=MASS, width=1.5, fill=tint(MASS, 0.85), layer=FILL)
    words(c, 6.8, 1.15, "the same seven carriers, the same tree")
