"""F6, Chapter 5, fig:tpo-animal. The ice melted by glowing charcoal and by a guinea pig for the same 224 grains of fixed air, from the paper of 1783."""

from _f6_05 import FIRE, GLASS, GREY, INK, SOURCE, WATER, box, figure, page, say, smooth, tint

CHARCOAL = 224 / 576 * 26.692                                     # ounces of ice for the same fixed air
ANIMAL = 13 + (72 + 13.5) / 576                                   # ounces of ice in ten hours
assert round(CHARCOAL, 1) == 10.4 and round(ANIMAL, 2) == 13.15 and round(ANIMAL - CHARCOAL, 1) == 2.8 and round(100 * CHARCOAL / ANIMAL) == 79


def pig(c, x, y, s, colour="#8B5E3C"):
    """A guinea pig from the side, the nose to the right, the feet at y."""
    for u in (-0.42, -0.3, 0.3, 0.42):
        c.segment((x + u * s, y + 0.12 * s), (x + u * s + 0.05 * s, y), color=colour, width=2.0)
    skin = smooth([(x + s * u, y + s * v) for u, v in ((-0.62, 0.2), (-0.6, 0.45), (-0.3, 0.62), (0.1, 0.6), (0.4, 0.58), (0.62, 0.46), (0.8, 0.28), (0.74, 0.17), (0.45, 0.08), (0.0, 0.05), (-0.45, 0.07), (-0.62, 0.2))])
    c.polygon(skin, color=colour, fill=tint(colour, 0.5), width=1.1)
    c.polygon(smooth([(x + s * u, y + s * v) for u, v in ((0.36, 0.56), (0.3, 0.42), (0.4, 0.36), (0.48, 0.46), (0.44, 0.58))]), color=colour, fill=tint(colour, 0.2), width=0.8)
    c.circle((x + 0.62 * s, y + 0.35 * s), 0.035 * s, n=14, color=INK, fill=INK)


@figure("f6-05-animal-and-ember", size=(4.77, 2.75), aspect="auto", kind="graph",
        alt="Two bars with the same foot, ounces of melted ice. Left, with a glowing piece of charcoal: 10.4. Right, with a guinea "
            "pig: 13.15. A dashed line leads from the top of the left bar to the right bar, and the piece above it is marked: 2.8 "
            "ounces, 21 percent. Under both stands: 224 grains of fixed air.")
def animal_and_ember(c):
    page(c, 4.77, 2.75)
    y = lambda ounces: 1.5 + 4.6 * ounces / 14
    say(c, 0.1, 6.65, "ounces of ice", pos="right", color=GREY)
    for n in range(0, 15, 2):
        c.segment((1.02, y(n)), (1.2, y(n)), color=GREY, width=1.0)
        say(c, 0.92, y(n), str(n), pos="left", color=GREY)
    c.segment((1.2, y(0)), (1.2, y(14)), color=GREY, width=1.0)
    c.segment((1.2, y(0)), (9.2, y(0)), color=GREY, width=1.0)
    box(c, 2.1, y(0), 4.5, y(CHARCOAL), tint(WATER, 0.45), GLASS, 1.2)
    box(c, 6.0, y(0), 8.4, y(CHARCOAL), tint(WATER, 0.45), GLASS, 1.2)
    box(c, 6.0, y(CHARCOAL), 8.4, y(ANIMAL), tint(SOURCE, 0.6), SOURCE, 1.4)
    c.segment((4.5, y(CHARCOAL)), (6.0, y(CHARCOAL)), color=INK, width=0.9, dash="dashed")
    say(c, 3.3, y(CHARCOAL) + 0.35, f"{CHARCOAL:.1f}", size="normalsize")
    say(c, 7.2, y(ANIMAL) + 0.35, f"{ANIMAL:.2f}", size="normalsize")
    say(c, 8.65, y((ANIMAL + CHARCOAL) / 2) + 0.24, ["the gap: 2.8 ounces,", "21 percent of the ice"], pos="right", color=SOURCE, lead=0.48)
    ember = [(2.75, 2.2), (2.95, 2.75), (3.4, 2.95), (3.8, 2.6), (3.85, 2.2), (3.3, 2.05)]
    c.polygon(ember, color="#7F1D1D", fill=tint(FIRE, 0.25), width=1.3)
    for a, b in (((3.0, 2.35), (3.3, 2.65)), ((3.35, 2.2), (3.65, 2.5))):
        c.segment(a, b, color="#7F1D1D", width=0.8)
    pig(c, 7.15, 2.1, 1.25)
    say(c, 3.3, 1.05, "charcoal", size="normalsize")
    say(c, 7.2, 1.05, "guinea pig", size="normalsize")
    say(c, 5.25, 0.4, "224 grains of fixed air from each of the two", color=GREY)
