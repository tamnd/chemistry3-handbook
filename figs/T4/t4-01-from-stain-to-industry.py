"""T4, Chapter 1, Section 3. Six things that met between a stain and an industry."""

from _t4_01 import FULL, GREY, MAUVE, NITROGEN, WOOD, arrow, barrel, cloth, figure, flask, page, panel, paper, person, ring, tint, words, works

COLOURS = "real"
H = 3.35


@figure("t4-01-from-stain-to-industry", size=(FULL, H), kind="drawing",
        alt="A flask with a violet stain on the left and a works on the right, with an arrow between them. Around the arrow six cards: a cheap material with a barrel of tar, a formula with a ring, a buyer with a violet cloth, a tool with a printing roller, money and a law with a sealed paper, and people who know how.")
def way(c):
    page(c, FULL, H)
    flask(c, 1.0, 3.6, 1.6)
    words(c, 1.0, 3.2, "a stain")
    works(c, 10.95, 3.6, 0.86)
    words(c, 12.0, 3.2, "an industry")
    arrow(c, [(2.0, 4.25), (10.75, 4.25)], colour=MAUVE, width=2.6)
    for k, name in enumerate(("a cheap material", "a formula", "a buyer", "a tool", "money and a law", "people who know")):
        x, y = 3.95 + 2.75 * (k % 3), 4.75 if k < 3 else 0.15
        panel(c, x - 1.33, y, x + 1.33, y + 3.6, name)
        base = y + 0.35
        if k == 0:
            barrel(c, x, base, 2.2)
        elif k == 1:
            ring(c, x, base + 1.05, 0.65, groups=[(0, r"$\mathrm{NH_2}$")], group=NITROGEN, width=1.3)
        elif k == 2:
            cloth(c, x - 0.75, base + 0.15, 1.1, 2.2, folds=4)
            person(c, x + 0.75, base, 1.9)
        elif k == 3:
            c.path([(x - 1.1, base + 0.45), (x + 1.1, base + 0.45)], color=MAUVE, width=3.0)
            c.circle((x, base + 1.25), 0.75, color="ink", width=1.2, fill=tint(WOOD, 0.4))
            c.circle((x, base + 1.25), 0.14, color="ink", width=1.0, fill="#ffffff")
            for a, b in ((0.42, 0.3), (-0.42, 0.3), (0, -0.5), (0.45, -0.25), (-0.45, -0.25), (0, 0.5)):
                c.circle((x + a, base + 1.25 + b), 0.11, color=None, width=0, fill=MAUVE)
            words(c, x, base + 0.12, "print on cloth", colour=GREY)
        elif k == 4:
            paper(c, x - 0.45, base + 1.2, 1.9)
            for j in range(4):
                c.rounded_rect(x + 0.42, base + 0.3 + 0.2 * j, x + 1.12, base + 0.48 + 0.2 * j, 0.08, color="ink", width=0.8, fill="#E9C46A")
        else:
            for j, d in enumerate((-0.75, 0, 0.75)):
                person(c, x + d, base + 0.2, 2.1, (MAUVE, "#0F6868", "#B45309")[j])
