"""F6, Chapter 2, fig:alc-riddle. The six lines of the riddle as a picture. Ours."""

from _f6_02 import COPPER, FULL, GREY, SILVER, WATER, W, figure, page, say, smooth, tint


def man(c, x, y, s, colour):
    """A plain figure without a face, that sits."""
    c.circle((x, y + 1.32 * s), 0.2 * s, color=colour, fill=tint(colour, 0.35), width=1.0)
    c.polygon([(x - 0.3 * s, y + 0.35 * s), (x + 0.3 * s, y + 0.35 * s), (x + 0.24 * s, y + 1.08 * s), (x - 0.24 * s, y + 1.08 * s)], color=colour, fill=tint(colour, 0.35), width=1.0)
    c.polygon([(x - 0.42 * s, y), (x + 0.42 * s, y), (x + 0.34 * s, y + 0.36 * s), (x - 0.34 * s, y + 0.36 * s)], color=colour, fill=tint(colour, 0.35), width=1.0)


@figure("f6-02-riddle-temple", size=(FULL * 0.95, 2.6), aspect="auto", kind="drawing",
        alt="A round temple of one white stone without a seam, with one narrow entrance. A snake lies as a step before it. Inside a man of copper sits in a spring. To the right stand two more men of the same form, "
            "one of silver and one of gold, with an arrow from each to the next.")
def temple(c):
    page(c, FULL * 0.95, 2.6)
    dome = smooth([(0.9, 0.5), (0.7, 2.0), (1.4, 4.2), (3.6, 5.5), (5.8, 4.2), (6.5, 2.0), (6.3, 0.5)])
    c.polygon(dome, color=GREY, fill="#F1F3F5", width=1.6)
    c.segment((0.2, 0.5), (W * 0.95 - 0.2, 0.5), color="#7C5A3A", width=1.2)
    room = smooth([(1.6, 0.9), (1.5, 2.0), (2.1, 3.7), (3.6, 4.6), (5.1, 3.7), (5.7, 2.0), (5.6, 0.9)])
    c.polygon(room, color=GREY, fill="#DDE3EA", width=1.0)
    c.polygon([(5.5, 0.5), (6.75, 0.5), (6.75, 1.7), (5.5, 1.7)], color=GREY, fill="#DDE3EA", width=1.0)
    c.polygon([(1.6, 0.9), (5.4, 0.9), (5.4, 1.35), (1.6, 1.35)], color=None, fill=tint(WATER, 0.6))
    man(c, 3.5, 1.05, 1.35, COPPER)
    for a, b in ((1.75, 2.6), (4.4, 5.3)):
        c.path([(a + (b - a) * k / 20, 1.35 + 0.05 * (-1) ** (k // 3)) for k in range(21)], color=WATER, width=1.0)
    snake = smooth([(6.6, 0.62), (7.0, 0.85), (7.4, 0.62), (7.8, 0.85), (8.2, 0.65), (8.55, 0.95)])
    c.path(snake, color="#3F7D3A", width=5.0)
    c.circle((8.58, 1.0), 0.13, color="#3F7D3A", fill="#3F7D3A", width=0.5)
    man(c, 9.55, 0.52, 1.35, SILVER)
    man(c, 11.85, 0.52, 1.35, "#C28F0E")
    c.path([(3.6, 3.15), (3.6, 3.75), (9.55, 3.75), (9.55, 2.75)], color=GREY, width=1.1, arrow="->", dash="dashed")
    c.path([(9.95, 2.2), (11.45, 2.2)], color=GREY, width=1.1, arrow="->", dash="dashed")
    say(c, 3.6, 5.9, "a temple of one stone")
    say(c, 2.35, 2.25, ["the", "spring"], color="#1F5F96")
    say(c, 7.6, 1.45, "the snake", color="#2F5F2B")
    say(c, 9.55, 0.15, "silver", color="#475569")
    say(c, 11.85, 0.15, "gold", color="#8A6A12")
    say(c, 3.5, 0.15, "copper", color=COPPER)
