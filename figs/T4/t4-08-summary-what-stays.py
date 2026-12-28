"""T4, Chapter 8: four products and what each of them leaves behind"""

from _t4_08 import bag, CHLORINE_INK, GREY, ground, GYPSUM_INK, heap, IRON_INK, page, PHOSPHATE_INK, POTASH_INK, SALT_INK, says, tint, TITAN_INK, words

from chb.figlib import FULL, figure

H = 3.0


@figure("t4-08-summary-what-stays", size=(FULL, H), aspect="auto", kind="drawing",
        alt="Four columns, each with a product above and a heap below. Phosphorus fertilizer: a heap of gypsum. Potash: a heap of table salt. White by the sulfate way: iron salt and thin acid. White by the chloride way: a small heap of iron chloride.")
def f(c):
    page(c, FULL, H)
    COLUMNS = ((1.75, ["phosphorus", "fertilizer"], PHOSPHATE_INK, "gypsum", GYPSUM_INK, 2.9, 1.7), (5.05, ["potash", ""], POTASH_INK, "table salt", SALT_INK, 2.7, 1.5),
               (8.35, ["white by the", "sulfate way"], TITAN_INK, "iron salt", IRON_INK, 2.6, 1.3), (11.65, ["white by the", "chloride way"], TITAN_INK, "iron chloride", CHLORINE_INK, 1.3, 0.6))
    ground(c, 0.1, 13.4, 1.6)
    for x, name, ink, rest, brown, wide, high in COLUMNS:
        bag(c, x, 4.75, 1.0, 1.35, ink=ink, k=0.75)
        words(c, x, 6.75, name if name[1] else name[0], colour=ink)
        words(c, x, 4.1, "and", colour=GREY)
        heap(c, x - wide / 2, x + wide / 2, 1.6, high, slope=0.55, ink=brown, k=0.7)
        words(c, x, 1.1, rest, colour=brown)
    says(c, 13.3, 0.35, "drawn, the heaps are not to scale")
