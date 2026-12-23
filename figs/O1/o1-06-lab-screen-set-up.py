"""O1, Chapter 6, fig:mir-lab-set-up. The lab from the side, and the card with its degrees from above."""

from _o1_06 import FILM, LIGHT, grey, page, polar, sweep, tint, words

from chb.figlib import FULL, figure

COLOURS = "real"
W = 0.9 * FULL
READ = 40                                                # degrees, only as an example


@figure("o1-06-lab-screen-set-up", size=(W, 2.95), aspect="auto", kind="apparatus",
        alt="From the side: a screen lies flat in a closed clear bag. A straight glass with syrup stands on it. A card with a film lies over the glass, and an eye looks "
            "straight down. From above: a card with a circle of degrees, the round film in the middle and an arrow at its edge, turned with the "
            "clock from zero.")
def set_up(c):
    page(c, W, 2.95)
    x = 3.55
    c.rounded_rect(x - 2.6, 0.75, x + 2.6, 1.55, 0.2, fill=tint("#93C5FD", 0.85), color="muted", width=0.9)
    c.rounded_rect(x - 2.2, 0.92, x + 2.2, 1.34, 0.06, fill="#23272E", color="ink", width=0.8)
    c.segment((x - 2.05, 1.34), (x + 2.05, 1.34), color="#5FC96B", width=3.0)
    c.path([(x - 0.85, 1.62), (x + 0.85, 1.62), (x + 0.85, 4.0), (x - 0.85, 4.0)], closed=True, fill="#EEF2D8", color=None)
    c.path([(x - 0.92, 4.75), (x - 0.92, 1.58), (x + 0.92, 1.58), (x + 0.92, 4.75)], color="ink", width=1.4)
    c.segment((x - 0.85, 4.0), (x + 0.85, 4.0), color="muted", width=0.9)
    for dx in (-1.72, 1.72):
        c.segment((x + dx * 0.35, 5.0), (x + dx, 5.0), color="#B08A55", width=4.0)
    c.segment((x - 0.6, 5.0), (x + 0.6, 5.0), color=FILM, width=3.0)
    c.segment((x, 5.95), (x, 1.5), color=tint(LIGHT, 0.35), width=1.6, dash="dashed")
    c.circle((x, 6.4), 0.34, n=50, fill="white", color="ink", width=1.0)      # the eye looks down
    c.circle((x, 6.22), 0.13, n=30, fill="ink", color=None)
    grey(c, x + 0.6, 6.4, "eye, straight above", pos="right")
    grey(c, x + 1.9, 5.0, "card and film", pos="right")
    grey(c, x + 1.1, 3.9, "syrup, up to here", pos="right")
    c.segment((x + 1.1, 2.0), (x + 0.75, 2.0), color="light", width=0.8)
    grey(c, x + 1.15, 2.0, "clear glass", pos="right")
    grey(c, x, 0.35, "screen with a green field, in a closed bag")
    x0, y0, r = 9.9, 2.85, 1.45
    c.rounded_rect(x0 - 2.0, y0 - 2.0, x0 + 2.0, y0 + 2.0, 0.06, fill="#F3E3C8", color="#B08A55", width=1.0)
    for k in range(0, 360, 10):
        a, b = polar(90 - k, r), polar(90 - k, r - (0.2 if k % 30 == 0 else 0.12))
        c.segment((x0 + a[0], y0 + a[1]), (x0 + b[0], y0 + b[1]), color="ink", width=0.7)
    for k in (0, 30, 60, 90):
        a = polar(90 - k, r + 0.26)
        words(c, x0 + a[0], y0 + a[1], rf"\small {k}°")
    c.circle((x0, y0), 0.95, n=70, fill=tint(FILM, 0.55), color=FILM, width=1.0)
    a, b = polar(90 - READ, 0.6), polar(90 - READ, 1.22)
    c.segment((x0 + a[0], y0 + a[1]), (x0 + b[0], y0 + b[1]), color=LIGHT, width=2.0, arrow="->")
    sweep(c, x0, y0, 0.45, 0, READ)
    grey(c, x0, 0.35, "the card, seen from above")
