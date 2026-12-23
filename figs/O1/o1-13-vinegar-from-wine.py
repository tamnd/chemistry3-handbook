"""O1, Chapter 13, fig:oxy-vinegar. Wine, ethanal and vinegar on three steps; the carbon atom that climbs is marked."""

from _o1_13 import OUT, arrow, lines, mark, page, star, words

from chb.figlib import FULL, figure
from chb.figlib.tikz import FILL

COLOURS = "real"
H = 2.75
WINE, VINEGAR, GLASS = "#8B1E3F", "#E7B55A", "#EEF2F5"


def wine(c, x, y):
    """A glass of wine with its foot at (x, y)."""
    bowl = [(-0.62, 2.3), (-0.66, 1.75), (-0.5, 1.25), (0, 1.0), (0.5, 1.25), (0.66, 1.75), (0.62, 2.3)]
    c.path([(x + a, y + b) for a, b in bowl], color=None, closed=True, fill=GLASS)
    c.path([(x + a, y + b) for a, b in bowl[1:-1]], color=None, closed=True, fill=WINE)
    c.path([(x + a, y + b) for a, b in bowl], color="ink", width=0.9, smooth=True)
    c.segment((x - 0.62, y + 2.3), (x + 0.62, y + 2.3), color="ink", width=0.7)
    c.segment((x, y + 1.0), (x, y + 0.06), color="ink", width=1.4)
    c.segment((x - 0.5, y + 0.04), (x + 0.5, y + 0.04), color="ink", width=1.6)


def vinegar(c, x, y):
    """A small bottle of vinegar with its floor at (x, y)."""
    out = [(-0.55, 0.03), (-0.55, 1.35), (-0.2, 1.75), (-0.2, 2.15), (0.2, 2.15), (0.2, 1.75), (0.55, 1.35), (0.55, 0.03)]
    c.path([(x + a, y + b) for a, b in out], color=None, closed=True, fill=GLASS)
    c.path([(x - 0.55, y + 0.03), (x - 0.55, y + 1.2), (x + 0.55, y + 1.2), (x + 0.55, y + 0.03)], color=None, closed=True, fill=VINEGAR)
    c.path([(x + a, y + b) for a, b in out], color="ink", width=0.9, closed=True)
    c.rounded_rect(x - 0.16, y + 2.1, x + 0.16, y + 2.45, 0.05, fill="#B08D6A", color="ink", width=0.7)


@figure("o1-13-vinegar-from-wine", size=(FULL, H), aspect="auto", kind="drawing",
        alt="Three steps that go up to the right. On the lowest one stands a glass of wine beside ethanol. On the middle one is ethanal. On the top one stands a bottle "
            "of vinegar beside ethanoic acid. In each molecule the carbon atom with the oxygen is marked, and the group CH3 stays the same.")
def vinegar_from_wine(c):
    page(c, FULL, H)
    ys = (0.95, 2.05, 3.15)
    xs = (0.15, 4.75, 8.9, 13.3)
    c.path([(xs[0], 0.15), (xs[0], ys[0]), (xs[1], ys[0]), (xs[1], ys[1]), (xs[2], ys[1]), (xs[2], ys[2]), (xs[3], ys[2]), (xs[3], 0.15)],
           color="muted", width=0.9, closed=True, fill="#F1F0EC", layer=FILL)
    wine(c, 0.95, ys[0])
    vinegar(c, 12.45, ys[2])
    red = "#C8102E"
    for x, y, parts, name in ((3.2, ys[0] + 1.65, ((180, "H_3C", 1, "ink", -0.13), (90, "H", 1, OUT), (270, "H", 1, OUT), (0, "OH", 1, red, 0.13)), "ethanol"),
                              (6.75, ys[1] + 1.5, ((180, "H_3C", 1, "ink", -0.13), (50, "O", 2, red), (-50, "H", 1, OUT)), "ethanal"),
                              (10.5, ys[2] + 1.5, ((180, "H_3C", 1, "ink", -0.13), (50, "O", 2, red), (-50, "OH", 1, red, 0.13)), "ethanoic acid")):
        mark(c, (x, y), "accent", 0.3, 0.75)
        star(c, (x, y), parts, bond=0.85)
        words(c, x, {"ethanol": ys[0], "ethanal": ys[1], "ethanoic acid": ys[2]}[name] - 0.4, name)
    arrow(c, (3.95, 3.65), (5.1, 4.15), "accent")
    arrow(c, (7.7, 4.85), (8.85, 5.35), "accent")
    lines(c, 3.15, 4.65, ["oxygen of the air,", "bacteria"], "mutedtext")
    words(c, 7.35, 5.65, "once more", "mutedtext")
