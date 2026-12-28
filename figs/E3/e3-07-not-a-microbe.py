"""E3, Chapter 7, fig:oil-not-a-microbe. Spoiled by microbes and spoiled by air, in six rows."""

from _e3_07 import BACK, FAT, FULL, GREY, GUARD, chain, figure, page, tint, words


@figure("e3-07-not-a-microbe", size=(FULL, 3.2), aspect="auto", kind="drawing",
        alt="A table with two columns, spoiled by microbes and spoiled by air, and six rows: who does it, needs water, needs "
            "oxygen, drying, light, and what grows.")
def not_a_microbe(c):
    page(c, FULL, 3.2)
    rows = (("who does it", "small living beings", "oxygen, in a chain"),
            ("water", "needed", "not needed"),
            ("oxygen", "some need it, some not", "needed"),
            ("drying the food", "stops them", "does not stop it"),
            ("light", "is no help to them", "makes new starts"),
            ("what grows", "their number", "hydroperoxides"))
    x = (0.2, 3.5, 8.6, 13.25)
    y, h = 7.2, 0.98
    c.polygon([(x[1], 0.3), (x[2], 0.3), (x[2], 7.95), (x[1], 7.95)], fill=tint(GUARD, 0.92), color=None, layer=BACK)
    c.polygon([(x[2], 0.3), (x[3], 0.3), (x[3], 7.95), (x[2], 7.95)], fill=tint(FAT, 0.86), color=None, layer=BACK)
    words(c, (x[1] + x[2]) / 2, 7.45, r"\textbf{spoiled by microbes}")
    words(c, (x[2] + x[3]) / 2, 7.45, r"\textbf{spoiled by air}")
    for k, (what, left, right) in enumerate(rows):
        top = y - 0.15 - 1.12 * k
        c.segment((x[0], top), (x[3], top), color=GREY, width=0.6)
        words(c, x[0] + 0.1, top - 0.56, what, pos="right", color="mutedtext")
        words(c, (x[1] + x[2]) / 2, top - 0.56, left)
        words(c, (x[2] + x[3]) / 2, top - 0.56, right)
    assert h < 1
