"""E1, Chapter 4, fig:sun-order. Shade first, then cloth, and cream for the skin that is left."""

from _e1_04 import CREAM, CREAMFILL, GREEN, SKIN, lines, page, polar, say, sun, tint
from _e1_12 import person

from chb.figlib import FILL, FULL, MAIN, figure


def hat(c, x, y, s=1.0):
    """A hat with a wide brim, with the middle of the brim at (x, y)."""
    c.path([(x - 0.3 * s, y), (x - 0.22 * s, y + 0.3 * s), (x + 0.22 * s, y + 0.3 * s), (x + 0.3 * s, y)], closed=True, color="ink", width=0.9, fill="#E7D3A1", layer=MAIN)
    c.path([(x - 0.62 * s, y - 0.04), (x + 0.62 * s, y - 0.04)], color="ink", width=2.4)


@figure("e1-04-shade-shirt-cream", size=(FULL, 2.5), kind="drawing",
        alt="Three pictures with the numbers 1 to 3. A person in the shade of a tree. A person with a wide hat and a long shirt. A hand's worth of bare skin with a tube of cream beside it.")
def order(c):
    page(c, FULL, 2.5)
    m = (2.3, 6.8, 11.2)
    for k, (x, a, b) in enumerate(zip(m, ("shade", "cloth", "cream"), ("in the middle hours", "a hat, long sleeves", "for what is left bare"), strict=True)):
        say(c, x, 0.95, rf"\textbf{{{k + 1}. {a}}}")
        say(c, x, 0.45, b, "mutedtext")
    x = m[0]
    c.path([(x + 0.55, 1.5), (x + 0.65, 3.7), (x + 0.95, 3.7), (x + 1.05, 1.5)], closed=True, color="ink", width=0.9, fill="#A98467", layer=FILL)
    c.path([polar((x + 0.55, 4.55), t, 1.55 + 0.12 * (t % 60 == 0)) if t <= 360 else None for t in range(0, 360, 20)], closed=True, color=GREEN, width=1.0, fill=tint(GREEN, 0.6), layer=FILL)
    person(c, (x - 0.35, 1.5), 0.28)
    sun(c, (x - 1.65, 5.6), 0.32)
    c.path([(x - 1.2, 1.5), (x + 2.0, 1.5)], color="ink", width=1.0)
    x = m[1]
    person(c, (x, 1.5), 0.5, dress=tint("#1D4ED8", 0.75))
    hat(c, x, 5.35, 1.0)
    c.path([(x - 1.4, 1.5), (x + 1.4, 1.5)], color="ink", width=1.0)
    x = m[2]
    c.path([(x - 1.75, 1.7), (x + 0.1, 1.7), (x + 0.1, 4.6), (x - 1.75, 4.6)], closed=True, color="muted", width=0.8, fill=SKIN, layer=FILL)
    c.path([(x - 1.55, 3.6), (x - 0.1, 3.75), (x - 0.15, 4.25), (x - 1.5, 4.15)], closed=True, color=CREAM, width=0.9, fill=CREAMFILL, layer=MAIN)
    lines(c, x - 0.82, 2.7, ("bare", "skin"))
    c.path([(x + 0.75, 2.2), (x + 1.55, 2.2), (x + 1.75, 4.9), (x + 0.55, 4.9)], closed=True, color=CREAM, width=1.2, fill="#FFF7E3", layer=FILL)
    c.rounded_rect(x + 0.85, 1.75, x + 1.45, 2.2, 0.05, color=CREAM, width=1.0, fill=tint(CREAM, 0.5))
    lines(c, x + 1.15, 3.8, ("SPF", "30"))
