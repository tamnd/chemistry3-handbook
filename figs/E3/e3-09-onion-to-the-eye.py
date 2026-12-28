"""E3, Chapter 9, fig:nos-onion. Four steps from the knife to the tear."""

from _e3_09 import (
    FULL,
    GREY,
    PROTEIN,
    SMELL,
    SUGAR,
    WATER,
    ball,
    drop,
    figure,
    hexagon,
    lines,
    math,
    page,
    panel,
    tint,
    words,
)


@figure("e3-09-onion-to-the-eye", size=(FULL, 2.35), aspect="auto", kind="story",
        alt="Four cards with arrows between them. 1, a knife cuts an onion. 2, two enzymes work on the store. 3, a gas goes up. 4, an eye "
            "with a tear.")
def onion(c):
    page(c, FULL, 2.35)
    x = [1.75 + 3.32 * k for k in range(4)]
    for k, (a, name) in enumerate(zip(x, ("the knife", "two enzymes", "a gas", "a tear"), strict=True)):
        panel(c, a - 1.4, 1.35, a + 1.4, 5.2, GREY, 0.96)
        words(c, a, 5.55, f"{k + 1}. {name}")
        if k < 3:
            c.path([(a + 1.45, 3.3), (a + 1.87, 3.3)], color=GREY, width=1.6, arrow="->")
    for r in (0.95, 0.68, 0.4):
        c.path([(x[0] + 0.1 + r * math.cos(math.radians(t)), 2.0 + r * 1.05 * math.sin(math.radians(t))) for t in range(0, 181, 6)], color="#A3476B", width=1.4, closed=True)
    c.polygon([(x[0] - 1.1, 3.6), (x[0] + 0.5, 3.6), (x[0] + 0.5, 4.05), (x[0] - 0.8, 4.05)], fill="#D1D5DB", color=GREY, width=1.1)
    c.polygon([(x[0] + 0.5, 3.72), (x[0] + 1.2, 3.72), (x[0] + 1.2, 3.98), (x[0] + 0.5, 3.98)], fill="#713F12", color="#713F12", width=0.8)
    lines(c, x[0], 0.7, ("walls", "break"), "mutedtext")
    for dy, dx in ((4.5, -0.8), (4.5, 0.0), (4.5, 0.8)):
        hexagon(c, x[1] + dx, dy, 0.2, SUGAR)
    for yy, t in ((3.6, "1st"), (2.45, "2nd")):
        c.circle((x[1], yy), 0.42, fill=tint(PROTEIN, 0.75), color=PROTEIN, width=1.2)
        words(c, x[1], yy, t, color=PROTEIN)
    c.path([(x[1], 3.12), (x[1], 2.93)], color=GREY, width=1.2, arrow="->")
    lines(c, x[1], 0.7, ("they change", "the store"), "mutedtext")
    for dx, dy in ((-0.7, 1.9), (0.1, 1.8), (0.6, 2.2), (-0.3, 2.6), (0.4, 3.0), (-0.6, 3.4), (0.1, 3.8), (0.7, 4.2), (-0.2, 4.6)):
        ball(c, x[2] + dx, dy, 0.1)
    c.path([(x[2] - 1.0, 2.4), (x[2] - 1.0, 4.4)], color=SMELL, width=1.4, arrow="->")
    lines(c, x[2], 0.7, ("propanethial", "S-oxide"), "mutedtext")
    a, y = x[3], 3.6
    lid = [(a - 1.0 + 0.1 * j, y + 0.55 * math.sin(math.pi * j / 20)) for j in range(21)]
    c.polygon([*lid, *[(2 * a - p[0], 2 * y - p[1]) for p in lid[1:-1]]], fill="white", color="ink", width=1.3)
    c.circle((a, y), 0.36, fill=tint(WATER, 0.4), color="ink", width=1.0)
    c.circle((a, y), 0.14, fill="ink", color="ink", width=0.8)
    drop(c, a + 0.35, 2.2, 0.2)
    lines(c, x[3], 0.7, ("the eye", "rinses"), "mutedtext")
