"""A2, Chapter 4, fig:frg-no-hydrogen. Who has a hydrogen atom on carbon 4, and who has no carbon 4."""

from _a2_04 import FULL, GREY, ION, count, figure, page, put, words

FOUR = (("hexanal", "hexanal", {6: 1, 5: 2, 4: 3, 3: 4}, "44 (100)"),
        ("hexan-2-one", "hexan-2-one", {5: 1, 4: 2, 3: 3, 2: 4}, "58 (67)"),
        ("pentan-3-one", "pentan-3-one", {3: 1, 2: 2, 1: 3, 5: 2, 6: 3}, ""),
        ("2,2-dimethylpropanal", "2-2-dimethylpropanal", {5: 1, 2: 2, 1: 3, 3: 3, 4: 3}, ""))


@figure("a2-04-no-hydrogen-no-peak", size=(FULL, 2.9), aspect="auto", kind="structure",
        alt="Four fields. Hexanal and hexan-2-one have the numbers 1 to 4 beside their chains, and carbon 4 carries hydrogen: their even peaks "
            "44 and 58 are there. Pentan-3-one and 2,2-dimethylpropanal end at carbon 3, and they have no tall even peak.")
def four(c):
    page(c, FULL, 2.9)
    for k, (name, file, chain, height) in enumerate(FOUR):
        x, y = 3.4 + 6.7 * (k % 2), 5.55 - 3.65 * (k // 2)
        c.rounded_rect(x - 3.25, y - 1.75, x + 3.25, y + 1.75, 0.12, color=GREY, width=0.8, fill="white")
        words(c, x, y + 1.35, name)
        d = put(c, file, x, y + 0.05 - 0.05 * (k == 3), 0.62 if k == 3 else 0.75)
        count(c, d, chain, lit=(4,))
        words(c, x, y - 1.35, "carbon 4 has hydrogen: " + height if height else "no carbon 4, no tall even peak", colour=ION if height else "mutedtext")
