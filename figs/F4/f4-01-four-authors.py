"""F4, Chapter 1, fig:nam-authors. The four authors and what each of them brought, as the book itself says it."""

from _f4_names import COUNT, MARK, MINUS, PLUS, STRUT, page, tint

from chb.figlib import FULL, figure

FOUR = (("Guyton de Morveau", ("had a first plan", "in 1782 and wrote", "down the rules"), PLUS),
        ("Lavoisier", ("told the Academy", "why names must", "follow the facts"), MARK),
        ("Fourcroy", ("explained the big", "table with all", "the new names"), COUNT),
        ("Berthollet", ("had shown what", "ammonia is", "made of"), MINUS))


@figure("f4-01-four-authors", size=(FULL, 1.55), aspect="auto", kind="map",
        alt="Four cards. Guyton de Morveau had a first plan in 1782 and wrote down the rules. Lavoisier told the Academy why names "
            "must follow the facts. Fourcroy explained the big table with all the new names. Berthollet had shown what ammonia is "
            "made of.")
def four_authors(c):
    page(c, FULL, 1.55)
    for k, (name, lines, colour) in enumerate(FOUR):
        x = 0.08 + 3.35 * k
        c.rounded_rect(x, 0.15, x + 3.22, 3.8, 0.1, color=colour, width=0.9, fill=tint(colour, 0.93))
        c.text((x + 1.61, 3.3), STRUT + name, color=colour)
        c.segment((x + 0.25, 2.85), (x + 2.97, 2.85), color=colour, width=0.6)
        for j, line in enumerate(lines):
            c.text((x + 1.61, 2.25 - 0.62 * j), STRUT + line)
