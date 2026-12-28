"""M3, Chapter 5, fig:idx-lab-bridge. The bridge of paper between two equal stacks of books, and its three forms from the end."""

from _propmap import (
    BACK,
    FULL,
    LOAD,
    MAIN,
    MARK,
    METAL,
    RIGHT,
    WOOD,
    arrow,
    figure,
    page,
    say,
    tint,
)


@figure("m3-05-lab-folded-bridge", size=(FULL, 3.4), kind="drawing",
        alt="Above, two equal stacks of books, at most 5 centimetres high, 20 centimetres apart. A strip of paper lies across the opening, a tray of paper stands on its middle, and coins lie in it. Below, the strip seen from its end in three forms: flat, with two folds, and in waves of 1 centimetre.")
def bridge(c):
    page(c, FULL, 3.4)
    c.segment((0.6, 4.2), (12.9, 4.2), color="ink", width=1.2)
    for x0, x1 in ((0.9, 3.9), (9.6, 12.6)):
        for j, ink in enumerate((METAL, RIGHT, WOOD)):
            c.rounded_rect(x0, 4.2 + 0.5 * j, x1, 4.7 + 0.5 * j, 0.06, color=ink, width=1.0, fill=tint(ink, 0.7), layer=BACK)
    c.polygon([(2.4, 5.72), (11.1, 5.72), (11.1, 6.0), (2.4, 6.0)], color="ink", width=1.0, fill="white", layer=MAIN)
    for j in range(1, 4):
        c.segment((2.4, 5.72 + 0.07 * j), (11.1, 5.72 + 0.07 * j), color="muted", width=0.5, layer=MAIN)
    c.path([(5.7, 6.45), (5.85, 6.03), (7.65, 6.03), (7.8, 6.45)], color="ink", width=1.6, layer=MARK)
    for i, n in enumerate((3, 4, 2)):
        for j in range(n):
            c.rounded_rect(6.05 + 0.5 * i, 6.08 + 0.13 * j, 6.5 + 0.5 * i, 6.2 + 0.13 * j, 0.04, color="ink", width=0.6, fill=tint("#B45309", 0.6), layer=MARK)
    arrow(c, (3.95, 4.95), (9.55, 4.95), "ink", 0.9, both=True)
    say(c, 6.75, 4.62, "opening 20 cm")
    arrow(c, (12.85, 4.25), (12.85, 5.68), "ink", 0.9, both=True)
    say(c, 11.6, 6.3, "5 cm at most", pos="right")
    say(c, 6.75, 7.4, "tray of paper with coins, one by one", color=LOAD)
    say(c, 2.6, 6.5, "the bridge", color="ink")
    c.segment((0.8, 1.9), (4.2, 1.9), color="ink", width=1.8)
    c.path([(5.0, 2.45), (5.0, 1.6), (8.4, 1.6), (8.4, 2.45)], color="ink", width=1.8)
    c.path([(9.2 + 0.34 * k, 2.15 if k % 2 else 1.65) for k in range(11)], color="ink", width=1.8)
    say(c, 6.75, 3.3, "the strip from its end", color="mutedtext")
    for x, w in ((2.5, "flat"), (6.7, "two folds"), (10.9, "waves of 1 cm")):
        say(c, x, 0.75, w)
