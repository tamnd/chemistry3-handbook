"""P3, Chapter 14, fig:cou-transfer-not-burst. The phosphate group goes from hand to hand, or is lost in the pool."""

from _p3_14 import FULL, GIBBS, GREY, OXYGEN, UP, ball, figure, math, page, tint, words

H = 3.5
BLUE = "#2F6690"


def nucleotide(c, x, y, groups):
    """A with its row of phosphate groups to the right."""
    c.rounded_rect(x, y - 0.27, x + 0.75, y + 0.27, 0.12, color=BLUE, fill=tint(BLUE, 0.75), width=0.9)
    c.text((x + 0.375, y), "A")
    for k in range(groups):
        px = x + 1.0 + 0.5 * k
        c.segment((px - (0.3 if k else 0.25), y), (px - 0.2, y), width=1.0)
        group(c, (px, y))
    return x + 1.0 + 0.5 * (groups - 1)


def group(c, p):
    c.circle(p, 0.2, color=UP, fill=tint(UP, 0.55), width=0.9)
    c.text(p, "P", size="footnotesize")


def sugar(c, x, y, oxygen=True):
    """A ring of six with one oxygen atom to the left."""
    ring = [(x + 0.38 * math.cos(math.radians(60 * k)), y + 0.38 * math.sin(math.radians(60 * k))) for k in range(6)]
    c.path(ring, closed=True, color=GIBBS, fill=tint(GIBBS, 0.85), width=1.1)
    if oxygen:
        c.segment((x - 0.38, y), (x - 0.55, y), width=1.0)
        ball(c, (x - 0.67, y), OXYGEN, 0.13)


@figure("p3-14-transfer-not-burst", size=(FULL, H), kind="mechanism",
        alt="Top row, three pictures: ATP with three phosphate groups stands beside a sugar with an oxygen atom; then the last group stands between ADP and the sugar with dashed bonds to both sides; then the sugar carries the group. The energy change is minus 19. "
            "Bottom row: ATP meets water, the group swims away into a pool of other phosphate groups, minus 31 kilojoules go off, and the sugar stays as it was.")
def transfer(c):
    page(c, FULL, H)
    words(c, (0.1, 8.5), "In hexokinase: the group is handed over", pos="right", colour=GIBBS)
    y = 7.1
    for x0, x1 in ((0.15, 4.2), (4.95, 8.9), (9.65, 13.3)):
        c.rounded_rect(x0, y - 0.85, x1, y + 0.85, 0.5, color=GREY, fill=tint(GREY, 0.95), width=0.8, dash="dashed")
    nucleotide(c, 0.3, y, 3)
    sugar(c, 3.65, y)
    c.arrow((2.35, y + 0.42), (2.95, y + 0.42), color=UP, width=1.0)
    end = nucleotide(c, 5.1, y, 2)
    group(c, (end + 0.62, y))
    c.segment((end + 0.21, y), (end + 0.41, y), width=1.0, dash="dashed")
    sugar(c, 8.35, y)
    c.segment((end + 0.83, y), (7.54, y), width=1.0, dash="dashed")
    nucleotide(c, 9.8, y, 2)
    group(c, (11.75, y))
    sugar(c, 12.75, y)
    for x in (4.3, 9.0):
        c.arrow((x, y), (x + 0.55, y), width=1.2)
    for x, t in ((2.2, "both are held side by side"), (6.95, "one bond opens as one forms"), (11.5, "ADP, and sugar with P")):
        words(c, (x, 5.95), t, size="footnotesize")
    words(c, (6.7, 5.35), "one reaction, $-19$ kJ/mol", colour=GIBBS)
    c.segment((0.1, 4.85), (13.3, 4.85), color="light", width=0.8)
    words(c, (0.1, 4.45), "With water: the group is let go", pos="right", colour=UP)
    y = 2.85
    nucleotide(c, 0.35, y, 3)
    words(c, (3.2, y), r"$\ce{+ H2O}$")
    sugar(c, 2.6, y - 1.35)
    c.arrow((4.1, y), (4.9, y), width=1.2)
    nucleotide(c, 5.2, y, 2)
    sugar(c, 6.6, y - 1.35)
    c.path([(8.1, 3.9), (8.1, 1.1), (13.0, 1.1), (13.0, 3.9)], width=1.1)
    c.path([(8.1, 1.1), (13.0, 1.1), (13.0, 3.5), (8.1, 3.5)], closed=True, color=None, fill=tint(BLUE, 0.88))
    for p in ((8.7, 2.9), (9.6, 1.7), (10.2, 3.0), (11.0, 2.1), (11.7, 3.0), (12.4, 1.8)):
        group(c, p)
    c.arrow((7.1, y), (8.35, 2.88), color=UP, width=1.2)
    words(c, (10.5, 0.65), "one more among many", size="footnotesize")
    words(c, (4.7, 0.35), "$-31$ kJ/mol go off as heat, and the sugar stays as it was", colour=UP, size="footnotesize")
