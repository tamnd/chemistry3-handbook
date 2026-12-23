"""A1, Chapter 1, fig:qst-good-water. One glass of water and four people who ask if it is good."""

from _a1_01 import STRUT, page, person, tint

from chb.figlib import FULL, figure

PEOPLE = (("the mother of a baby", ("Are there germs?", "Is there nitrate?"), "#BE123C", 0), ("the brewer", ("How much calcium?",), "#B45309", 1),
          ("the gardener", ("How much salt?",), "#0F6868", 2), ("the judge", ("Is this one substance in it?", "And how sure are you?"), "#86198F", 3))


@figure("a1-01-good-water-for-whom", size=(FULL, 2.35), aspect="auto", kind="drawing",
        alt="A glass of water in the middle and four people round it. The mother of a baby asks about germs and nitrate, the brewer about calcium, "
            "the gardener about salt, and the judge about one substance and how sure the laboratory is.")
def water(c):
    page(c, FULL, 2.35)
    x, y = 6.73, 1.75
    c.polygon([(x - 0.62, y + 1.9), (x + 0.62, y + 1.9), (x + 0.5, y + 0.08), (x - 0.5, y + 0.08)], fill="#CFE6F5", color=None)
    c.path([(x - 0.72, y + 2.35), (x - 0.53, y), (x + 0.53, y), (x + 0.72, y + 2.35)], color="ink", width=1.4)
    c.segment((x - 0.62, y + 1.9), (x + 0.62, y + 1.9), color="#5B8DB0", width=1.0)
    for who, asks, colour, k in PEOPLE:
        left, up = k in (0, 2), k < 2
        px, py = (0.75 if left else 12.7), (3.95 if up else 0.4)
        person(c, px, py, 1.55, colour)
        c.text((px + (0.75 if left else -0.75), py + 1.45), STRUT + who, pos="right" if left else "left", color="mutedtext")
        x0, x1 = (1.55, 5.35) if left else (7.95, 11.9)
        if k == 3:
            x0 = 7.75
        y1 = py + 1.1
        h = 0.52 * len(asks) + 0.12
        c.rounded_rect(x0, y1 - h, x1, y1, 0.12, fill=tint(colour, 0.9), color=colour, width=0.8)
        for i, t in enumerate(asks):
            c.text(((x0 + x1) / 2, y1 - 0.32 - 0.52 * i), STRUT + t)
        c.arrow((x1 + 0.05, y1 - h / 2) if left else (x0 - 0.05, y1 - h / 2), (x - 0.85 if left else x + 0.85, y + (1.75 if up else 0.7)), color=colour, width=0.9)
    c.text((x, 1.35), STRUT + "Is it good?")
