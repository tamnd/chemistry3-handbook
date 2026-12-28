"""E3, Chapter 12, fig:mbc-summary. The foods of the chapter with their workers, their food and their waste."""

from _e3_12 import (
    ACID,
    ALCOHOL,
    CELL,
    FULL,
    INK,
    PROTEIN,
    SOY,
    figure,
    page,
    tint,
    words,
)


@figure("e3-12-summary-who-does-what", size=(FULL, 3.5), aspect="auto", kind="drawing",
        alt="A table with six rows. Yoghurt: bacteria eat lactose and leave lactic acid. Cheese with holes: a second group eats "
            "lactate and leaves two acids and gas. Soy sauce: a mould, then bacteria and yeast eat starch and protein and leave "
            "sugars, glutamate and smells. Bread and beer: yeast eats sugar and leaves alcohol and gas. Vinegar: bacteria with air "
            "eat alcohol and leave acetic acid. Cabbage: groups in a row eat sugar and leave lactic acid.")
def summary_who_does_what(c):
    page(c, FULL, 3.5)
    X = (0.35, 3.55, 7.0, 9.95)
    for x, t in zip(X, ("food", "who works", "eats", "leaves"), strict=True):
        words(c, x, 8.35, t, "right", "mutedtext")
    ROWS = (("yoghurt", "bacteria", "lactose", "lactic acid", ACID), ("cheese with holes", "a second group", "lactate", "two acids, gas", "#A16207"), ("soy sauce", "mould, then others", "starch, protein", "sugars, glutamate", SOY),
            ("bread and beer", "yeast", "sugar", "alcohol, gas", ALCOHOL), ("vinegar", "bacteria with air", "alcohol", "acetic acid", PROTEIN), ("cabbage", "groups in a row", "sugar", "lactic acid", CELL))
    for k, (*row_, color) in enumerate(ROWS):
        y = 7.35 - 1.28 * k
        c.rounded_rect(0.15, y - 0.52, 13.31, y + 0.52, 0.1, fill=tint(color, 0.9), color=color, width=0.9)
        for x, t in zip(X, row_, strict=True):
            words(c, x, y, t, "right", color if x == X[0] else INK)
