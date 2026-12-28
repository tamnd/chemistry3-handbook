"""T4, Chapter 8: what becomes of one tonne of pure rock"""

from _t4_08 import ACID_INK, arrow, band, GREY, ground, GYPSUM_INK, heap, page, panel, PHOSPHATE_INK, ROCK_INK, SALT_INK, says, WET, wheat, words

from chb.figlib import FULL, figure

H = 2.9


@figure("t4-08-two-lines-from-one-rock", size=(FULL, H), aspect="auto", kind="drawing",
        alt="Three bands come from the left into a box: 1.00 t of rock, 0.97 t of sulfuric acid, 0.36 t of water. Two bands leave it to the right. The upper one, thin: 0.58 t of phosphoric acid, to the fields. The lower one, three times as wide: 1.71 t of gypsum, to the heap. A thin line at the bottom: 0.04 t of hydrogen fluoride, caught.")
def f(c):
    page(c, FULL, H)
    s = 1.05                                       # centimetres for a tonne
    y = 4.9
    panel(c, 5.15, 2.6, 6.75, 5.5, GREY)
    words(c, 5.95, 4.05, ["acid", "meets", "rock"])
    for name, ink, q in (("rock", ROCK_INK, 5.9), ("sulfuric acid", ACID_INK, 4.1), ("water", SALT_INK, 2.6)):
        w = s * WET[name]
        band(c, (3.1, q), (5.15, y - w / 2), w, ink)
        words(c, 2.95, q, [name, f"{WET[name]:.2f} t"], pos="left", colour=ink)
        y -= w
    y = 4.9
    for name, ink, q in (("phosphoric acid", PHOSPHATE_INK, 5.9), ("gypsum", GYPSUM_INK, 3.1)):
        w = s * WET[name]
        band(c, (6.75, y - w / 2), (9.2, q), w, ink)
        y -= w
    words(c, 7.9, 6.75, ["phosphoric acid", f"{WET['phosphoric acid']:.2f} t"], colour=PHOSPHATE_INK)
    words(c, 8.3, 1.65, ["gypsum", f"{WET['gypsum']:.2f} t"], colour=GYPSUM_INK)
    c.path([(5.6, 2.6), (5.6, 1.3), (4.6, 1.3)], color=GREY, width=1.0, arrow="->")
    words(c, 4.45, 1.3, ["hydrogen fluoride", f"{WET['hydrogen fluoride']:.2f} t, must be caught"], pos="left", colour=GREY)
    ground(c, 9.6, 12.9, 5.3)
    for i in range(9):
        wheat(c, 9.85 + 0.34 * i, 5.3, 1.1)
    heap(c, 9.5, 13.1, 2.2, 1.75, slope=0.6)
    ground(c, 9.3, 13.25, 2.2)
    says(c, 13.3, 0.35, "computed")
