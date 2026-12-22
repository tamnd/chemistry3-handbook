"""F4, Chapter 1, fig:nam-reasons. Five names of one substance, each with the reason of the people who gave it."""

from _f4_names import COUNT, MARK, card, heap, page

from chb.figlib import FULL, figure

ROWS = (("the cook", "baking soda", "what is it for?"), ("the spa", "Sel de Vichy", "where is it from?"),
        ("the chemist", "sodium hydrogencarbonate", "what is it made of?"), ("the food office", "E 500(ii)", "which line of the list?"),
        ("the register", "144-55-8", "which record?"))


@figure("f4-01-names-to-substance", size=(FULL, 2.45), aspect="auto", kind="map",
        alt="Five people or offices, each with a question and the name that came from it. The cook asks what it is for: baking soda. "
            "The spa asks where it is from: Sel de Vichy. The chemist asks what it is made of: sodium hydrogencarbonate. The "
            "food office asks for the line of its list: E 500(ii). The register asks for the record: 144-55-8. Five arrows go "
            "to one heap of powder.")
def names_to_substance(c):
    page(c, FULL, 2.45)
    for k, (who, name, why) in enumerate(ROWS):
        y = 5.55 - 1.2 * k
        c.text((0.1, y + 0.2), r"\strut " + who, pos="right", gap=0)
        c.text((0.1, y - 0.22), r"\strut " + why, pos="right", gap=0, color="mutedtext")
        card(c, 6.35, y, name, 4.4, colour=(COUNT, COUNT, MARK, None, None)[k])
        c.arrow((8.7, y), (10.35, 3.15 + 0.22 * (2 - k)), color="muted")
    heap(c, 11.85, 2.45, 2.5, 1.35, grains=11)
    c.text((11.85, 2.1), r"\strut one substance", color="mutedtext")
