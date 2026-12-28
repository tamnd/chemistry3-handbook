"""T4, Chapter 8: from bones to a powder, and the strips of the field"""

from _t4_08 import ACID_INK, arrow, bag, GREY, ground, page, panel, PHOSPHATE_INK, ROCK_INK, says, tint, wheat, words

from chb.figlib import FULL, figure

H = 2.7


@figure("t4-08-bones-to-superphosphate", size=(FULL, H), aspect="auto", kind="drawing",
        alt="On the left bones and a lump of rock, a plus sign and a jar with the word acid. An arrow leads to a bag with the words superphosphate, 1842. A second arrow leads to a field with four strips: nothing, with low wheat; phosphate alone, a bit higher; nitrogen alone, higher; both, the highest.")
def f(c):
    page(c, FULL, H)
    def bone(x, y, dx, dy):
        c.segment((x, y), (x + dx, y + dy), color=GREY, width=5.5)
        c.segment((x, y), (x + dx, y + dy), color="#F5EFE2", width=4.0)
        for p in ((x, y), (x + dx, y + dy)):
            for d in (-0.09, 0.09):
                c.circle((p[0] + d * dy / 0.9, p[1] - d * dx / 0.9), 0.12, fill="#F5EFE2", color=GREY, width=0.7)
    bone(0.5, 5.0, 1.1, 0.45)
    bone(0.6, 5.75, 1.0, -0.35)
    c.polygon([(0.55, 3.2), (0.9, 2.9), (1.6, 3.0), (1.75, 3.6), (1.3, 4.0), (0.7, 3.85)], fill=tint(ROCK_INK, 0.45), color="ink", width=1.0)
    words(c, 1.15, 4.4, "or")
    words(c, 1.15, 2.5, "bones or rock")
    words(c, 2.25, 4.4, "$+$")
    c.path([(2.75, 5.0), (2.75, 3.6), (3.65, 3.6), (3.65, 5.0)], color="ink", width=1.1)
    c.polygon([(2.75, 3.6), (3.65, 3.6), (3.65, 4.6), (2.75, 4.6)], fill=tint(ACID_INK, 0.75), color=None)
    words(c, 3.2, 3.15, "acid")
    arrow(c, [(3.95, 4.4), (4.75, 4.4)])
    bag(c, 5.85, 3.45, 1.7, 1.9, ("super-", "phosphate"), PHOSPHATE_INK, title="1842")
    arrow(c, [(6.95, 4.4), (7.7, 4.4)])
    heights = (0.75, 0.95, 1.35, 2.2)
    for k, (h, lines) in enumerate(zip(heights, (["nothing"], ["only", "phosphate"], ["only", "nitrogen"], ["both"]))):
        x = 7.75 + 1.42 * k
        c.polygon([(x, 2.2), (x + 1.2, 2.2), (x + 1.2, 2.6), (x, 2.6)], fill=tint(ROCK_INK, 0.55), color=None)
        for i in range(4):
            wheat(c, x + 0.18 + 0.27 * i, 2.45, h)
        words(c, x + 0.6, 1.6, lines)
    words(c, 10.6, 5.6, "strips of one field, side by side")
    words(c, 4.1, 1.3, ["the powder:", "phosphate that dissolves"], colour=PHOSPHATE_INK)
    says(c, 13.3, 0.35, "drawn, the heights are invented")
