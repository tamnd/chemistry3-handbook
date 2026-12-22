"""F2, How to use this book, fig:f2-three-kinds. The three kinds of lab: at the kitchen table, on paper, and in a laboratory with a teacher."""

from _f2_01 import CALM, CLOTH, STEEL, WATER, WOOD, glass, person, table, words
from _f2_07 import clip

from chb.figlib import FULL, figure, tint

COLOURS = "real"
TEXT = [("home lab", "You do it.", ["the kit, the safety box,", "sometimes an adult"]),
        ("paper lab, data lab", "You do it.", ["a pencil or a spreadsheet,", "no substance at all"]),
        ("supervised page", "You read it.", ["a teacher, a hood and", "a written instruction"])]


def goggles(c, x, y, h):
    """Safety glasses for a person of the height h (_f2_01.py) who looks to the right."""
    y += 0.875 * h
    c.segment((x - 0.1 * h, y), (x + 0.1 * h, y), color=CALM, width=1.4)
    c.rounded_rect(x - 0.01 * h, y - 0.035 * h, x + 0.115 * h, y + 0.035 * h, 0.04, fill=tint(CALM, 0.7), color=CALM, width=1.2)


@figure("f2-00-home-paper-supervised", size=(FULL, 2.55), kind="drawing",
        alt="Three drawings. A person at a kitchen table with a scale, a bowl and paper clips: a home lab, you do it. A sheet with a drawn plate, a ruler "
            "and a pencil: a paper lab, you do it. Two persons at a hood with a flask behind its glass front: a supervised page, you read it.")
def kinds(c):
    c.view(0, 13.4, -2.0, 4.5)
    for i, (name, who, lines) in enumerate(TEXT):
        x0 = 4.6 * i
        c.rounded_rect(x0, 0, x0 + 4.2, 4.4, 0.12, fill="white", color="light", width=0.9)
        c.text((x0 + 2.1, -0.38), name, color="accent", gap=0)
        words(c, x0 + 2.1, -0.85, [who, *lines], size="small", step=0.42)

    person(c, 0.95, 0.25, 3.4, cloth=CLOTH[0], arms=[[(0.1, 0.7), (0.2, 0.6), (0.34, 0.56)], [(-0.1, 0.7), (-0.16, 0.55), (-0.1, 0.42)]])
    goggles(c, 0.95, 0.25, 3.4)
    table(c, 1.6, 4.0, 1.6, floor=0.25)
    c.rounded_rect(1.8, 1.6, 2.75, 1.78, 0.04, fill=tint(STEEL, 0.5), color="ink", width=0.7)
    c.path([(1.95, 1.78), (1.95, 2.05), (2.6, 2.05), (2.6, 1.78)], fill=tint(WOOD, 0.6), color=WOOD, width=0.9)
    for k in range(2):
        clip(c, (3.05 + 0.02 * k, 1.68 + 0.14 * k), size=0.13, angle=90)
    glass(c, 3.65, 1.6, 0.42, 0.6)

    c.polygon([(5.1, 0.45), (7.6, 0.45), (7.6, 3.95), (5.1, 3.95)], fill="white", color="ink", width=0.8)
    c.polygon([(5.75, 1.1), (6.95, 1.1), (6.95, 3.6), (5.75, 3.6)], fill=tint(STEEL, 0.9), color=STEEL, width=0.8)
    c.segment((5.75, 1.45), (6.95, 1.45), color=STEEL, width=0.7)
    c.segment((5.75, 3.3), (6.95, 3.3), color=STEEL, width=0.7, dash="dashed")
    for x, y in ((6.05, 1.95), (6.35, 1.95), (6.35, 2.85), (6.65, 2.85)):
        c.circle((x, y), 0.11, fill=tint(WATER, 0.3), color=WATER, width=0.6)
    c.path([(8.2, 0.75), (7.35, 2.05)], color="#C08A1E", width=4.0)
    c.path([(7.35, 2.05), (7.24, 2.22)], color="ink", width=2.0)

    c.polygon([(11.55, 1.35), (13.15, 1.35), (13.15, 4.1), (11.55, 4.1)], fill=tint(WATER, 0.92), color="ink", width=1.0)
    c.polygon([(11.55, 2.75), (13.15, 2.75), (13.15, 4.1), (11.55, 4.1)], fill=tint(WATER, 0.7), color=WATER, width=1.0)
    c.polygon([(11.4, 0.25), (13.3, 0.25), (13.3, 1.35), (11.4, 1.35)], fill=tint(STEEL, 0.6), color="ink", width=0.8)
    c.path([(12.5, 1.35), (13.0, 1.35), (12.84, 1.95), (12.84, 2.2), (12.66, 2.2), (12.66, 1.95)], closed=True, fill=tint(WATER, 0.6), color="ink", width=0.8)
    person(c, 9.9, 0.25, 3.5, cloth="#8A94A0", arms=[[(0.1, 0.7), (0.15, 0.56), (0.1, 0.44)], [(-0.1, 0.7), (-0.15, 0.55), (-0.1, 0.42)]])
    person(c, 10.75, 0.25, 3.1, cloth=CLOTH[3], arms=[[(0.1, 0.7), (0.25, 0.62), (0.5, 0.58)]], hair="#8A5A2B")
    goggles(c, 9.9, 0.25, 3.5)
    goggles(c, 10.75, 0.25, 3.1)
