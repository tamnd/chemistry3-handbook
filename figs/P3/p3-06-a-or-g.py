"""P3, Chapter 6, fig:gib-a-or-g. An open cup and a rigid vessel, each in a bath."""

from _p3_06 import COLD, FREE, GREY, STOCK, WATER, WORK, cup, page, say, tint

from chb.figlib import WIDE, figure

H = 2.75


@figure("p3-06-a-or-g", size=(WIDE, H), kind="drawing",
        alt="Left: an open cup, and the air presses on the liquid. T and p are fixed, G falls. Right: a vessel with a thick wall and a screwed lid. T and V are fixed, A falls.")
def wall_decides(c):
    page(c, WIDE, H)
    for x, name in ((2.7, "open cup"), (8.1, "rigid vessel")):
        c.rounded_rect(x - 2.45, 1.95, x + 2.45, 6.1, 0.15, color=COLD, width=0.8, fill=tint(COLD, 0.9))
        say(c, x, 6.5, name, size="large")
        say(c, x - 2.3, 2.25, "bath, $T$", COLD, "right", gap=0)
    cup(c, 2.7, 2.75, 1.6, "water", 0.7, handle=False)
    for dx in (-0.6, 0, 0.6):
        c.arrow((2.7 + dx, 5.85), (2.7 + dx, 4.35), color=WORK, width=1.4)
    say(c, 3.45, 5.5, "$p$", WORK, "right")
    x, y0, y1 = 8.1, 2.75, 5.0
    c.polygon([(x - 1.25, y0 - 0.25), (x + 1.25, y0 - 0.25), (x + 1.25, y1), (x - 1.25, y1)], fill=tint(GREY, 0.35), color=STOCK, width=1.0)
    c.polygon([(x - 0.95, y0 + 0.05), (x + 0.95, y0 + 0.05), (x + 0.95, y1), (x - 0.95, y1)], fill="white", color=STOCK, width=0.8)
    c.polygon([(x - 0.95, y0 + 0.05), (x + 0.95, y0 + 0.05), (x + 0.95, y0 + 1.1), (x - 0.95, y0 + 1.1)], fill=tint(WATER, 0.72), color=None)
    c.polygon([(x - 1.5, y1), (x + 1.5, y1), (x + 1.5, y1 + 0.35), (x - 1.5, y1 + 0.35)], fill=tint(GREY, 0.35), color=STOCK, width=1.0)
    for s in (-1, 1):
        c.polygon([(x + 1.1 * s - 0.13, y1 + 0.35), (x + 1.1 * s + 0.13, y1 + 0.35), (x + 1.1 * s + 0.13, y1 + 0.55), (x + 1.1 * s - 0.13, y1 + 0.55)], fill=GREY, color=STOCK, width=0.7)
    say(c, x, 4.35, "$V$", "ink")
    for x, held, falls in ((2.7, "held: $T$ and $p$", "$G = H - TS$ falls"), (8.1, "held: $T$ and $V$", "$A = U - TS$ falls")):
        say(c, x, 1.4, held)
        say(c, x, 0.7, falls, FREE, size="large")
