"""F6, Chapter 12, fig:brd-opening. A full hall in Bristol, a speaker, and a loaf that we have put on the table."""

from _f6_12 import (
    CREAM,
    FULL,
    GREY,
    INK,
    SOURCE,
    WOOD,
    W,
    bold,
    box,
    figure,
    loaf,
    math,
    page,
    person,
    rect,
    say,
    tint,
)


@figure("f6-12-opening-hall-in-bristol", size=(FULL, 3.0), aspect="auto", kind="story",
        alt="A large hall seen from the last row. In front stands a stage with a table, a big loaf on it, and one person without a face behind a desk. Three tall windows show an evening sky. In the hall sit four rows of people, seen from behind. "
            "Beside the loaf stands: until when?")
def hall(c):
    page(c, FULL, 3.0)
    rect(c, 0, 0, W, 7.6, GREY, "#F4EFE4", 1.0)
    for x in (2.2, 6.73, 11.26):
        pts = [(x - 0.75, 4.4), (x - 0.75, 6.2)] + [(x - 0.75 * math.cos(math.pi * k / 20), 6.2 + 0.75 * math.sin(math.pi * k / 20)) for k in range(21)] + [(x + 0.75, 4.4)]
        c.polygon(pts, color=WOOD, fill="#33415F", width=1.6)
        c.segment((x, 4.4), (x, 6.95), color=WOOD, width=1.0)
        c.segment((x - 0.75, 5.6), (x + 0.75, 5.6), color=WOOD, width=1.0)
    rect(c, 2.3, 2.75, 11.2, 3.3, WOOD, tint(WOOD, 0.35), 1.2)
    person(c, 5.0, 3.72, INK, 1.35)
    rect(c, 4.35, 3.3, 5.65, 4.1, WOOD, tint(WOOD, 0.55), 1.2)
    rect(c, 6.9, 3.95, 9.7, 4.1, WOOD, tint(WOOD, 0.5), 1.1)
    for x in (7.1, 9.5):
        c.segment((x, 3.95), (x, 3.3), color=WOOD, width=2.4)
    loaf(c, 8.3, 4.1, 1.7)
    box(c, 9.55, 4.62, 11.95, 5.3, SOURCE, "white", 1.1)
    c.segment((9.55, 4.8), (9.2, 4.62), color=SOURCE, width=1.1)
    say(c, 10.75, 4.96, "until when?", color=SOURCE, size="small")
    for j, (y, s) in enumerate(((1.95, 0.8), (1.35, 0.92), (0.72, 1.05), (0.02, 1.2))):
        n = 15 - 2 * j
        step = (W - 0.6) / n
        for k in range(n):
            x = 0.3 + (k + 0.5) * step + (0.12 if j % 2 else -0.05)
            person(c, x, y, ("#475569", "#6B5B4B", "#57534E")[(k + 2 * j) % 3], s)
    box(c, 0.25, 6.72, 4.3, 7.38, GREY, CREAM, 0.8)
    say(c, 2.27, 7.05, bold("Bristol, 7 September 1898"))
