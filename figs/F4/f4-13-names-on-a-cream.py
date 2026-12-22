"""F4, Chapter 13, fig:wor-cream. The list of an invented cream, and what the words mean."""

from _f4_world import COUNT, MARK, PLUS, STRUT, VIOLET, page, tint

from chb.figlib import FULL, figure

ROWS = (("Aqua", "Latin", "water", PLUS), ("Glycerin", "English", "propane-1,2,3-triol", MARK), ("Butyrospermum parkii butter", "Latin, a plant", "the fat of the shea tree", PLUS),
        ("Tocopherol", "English", "vitamin E", MARK), ("Mentha piperita oil", "Latin, a plant", "peppermint oil", PLUS), ("Parfum", "French", "a scent, a mixture", VIOLET),
        ("CI 42090", "a number", "a blue colour, E 133 in food", COUNT))


@figure("f4-13-names-on-a-cream", size=(FULL, 1.95), aspect="auto", kind="drawing",
        alt="A tube of cream with a list of seven words, and beside each word its language and its meaning. Aqua: Latin, water. Glycerin: "
            "English, propane-1,2,3-triol. Butyrospermum parkii butter: Latin, the fat of the shea tree. Tocopherol: English, vitamin E. "
            "Mentha piperita oil: Latin, peppermint oil. Parfum: French, a scent. CI 42090: a number, a blue colour, E 133 in food.")
def names_on_a_cream(c):
    page(c, FULL, 1.95)
    c.polygon([(0.15, 0.1), (5.15, 0.1), (5.35, 4.85), (-0.02, 4.85)], fill=tint(MARK, 0.72), width=1.0)
    c.rounded_rect(0.3, 0.3, 5.05, 4.65, 0.12, fill="white", width=0.8)
    for i, (words, language, meaning, colour) in enumerate(ROWS):
        y = 4.3 - 0.6 * i
        c.text((0.45, y), STRUT + words, pos="right", gap=0, color=colour)
        c.segment((5.1, y), (5.75, y), color=colour, width=0.8)
        c.text((5.9, y), STRUT + language, pos="right", gap=0, color=colour)
        c.text((8.6, y), STRUT + meaning, pos="right", gap=0)
