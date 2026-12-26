"""O2, Chapter 13, fig:sug-three-views. Glucose on a spoon, in water, and on paper."""

from _o2_13 import GREY, Open, oval, page, polar, say, specks, tint

from chb.figlib import FULL, figure

H = 2.7
WATER = "#2F7FB5"


@figure("o2-13-three-views-glucose", size=(FULL, H), aspect="auto", kind="three-views",
        alt="Three fields. What you see: a spoon with white crystals over a glass of water. What the molecules do: many closed rings in water and one open chain among them. What we write: a ring with OH down, below it the open chain, below it a ring with OH up, with arrows both ways.")
def views(c):
    page(c, FULL, H)
    for k, words in enumerate(("What you see", "What the molecules do", "What we write")):
        x = 0.05 + 4.5 * k
        c.rounded_rect(x, 0.65, x + 4.35, 6.75, 0.15, color="light", width=0.8, fill="white")
        say(c, x + 2.17, 0.3, words)
    c.polygon([(1.35, 1.0), (3.0, 1.0), (3.12, 3.0), (1.23, 3.0)], color=None, fill=tint(WATER, 0.85))
    c.path([(1.15, 4.0), (1.35, 1.0), (3.0, 1.0), (3.2, 4.0)], color=GREY, width=1.3)
    c.segment((2.6, 5.3), (4.15, 5.95), color=GREY, width=3.0)
    oval(c, (2.0, 5.05), 0.75, 0.24, fill=tint(GREY, 0.75))
    specks(c, (1.55, 5.05, 2.45, 5.5), 24, 5, (0.05, 0.1))
    c.rounded_rect(4.75, 0.9, 8.7, 6.5, 0.12, color=None, fill=tint(WATER, 0.9))
    for n, (x, y, turn) in enumerate(((5.5, 5.7, 10), (7.0, 5.9, 50), (8.0, 4.9, 25), (5.4, 3.0, 35), (6.4, 1.7, 5), (7.95, 1.75, 40), (8.05, 3.2, 15), (5.45, 1.6, 20), (5.5, 4.35, 0))):
        p = [(x + 0.36 * polar(60 * k + turn)[0], y + 0.36 * polar(60 * k + turn)[1]) for k in range(6)]
        c.polygon(p, color=GREY, width=1.6)
        c.circle(p[0], 0.11, color="ink", width=0.4, fill="#D22B2B")
    zig = [(6.15, 3.55), (6.45, 3.9), (6.85, 3.6), (7.15, 3.95), (7.5, 3.65), (7.4, 3.2)]
    c.path(zig, color="ink", width=2.0)
    c.circle(zig[-1], 0.11, color="ink", width=0.4, fill="#D22B2B")
    say(c, 6.75, 2.75, "one is open")
    for y, way, bond, words in ((5.4, "down", True, "α"), (3.55, "down", False, "open"), (1.62, "up", True, "β")):
        Open(c, 11.05, y, 0.66, way, bond, "O" if bond else "OH", "OH" if bond else "O", not bond, numbers=(), wide=1.0)
        say(c, 9.4, y, words, pos="right")
    c.path([(12.75, 5.2), (12.75, 3.9)], color="ink", width=0.9, arrow="<->")
    c.path([(12.75, 3.3), (12.75, 2.0)], color="ink", width=0.9, arrow="<->")
