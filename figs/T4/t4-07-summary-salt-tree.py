"""T4, Chapter 7: from salt to its two trees."""

from _t4_07 import arrow, CHLORINE_INK, ENERGY, GONE, GREY, HYDROGEN_INK, MASS, page, panel, ROUND, SALT_INK, says, SODA_INK, unit, words

from chb.figlib import FULL, figure

H = 3.2


@figure("t4-07-summary-salt-tree", size=(FULL, H), aspect="auto", kind="drawing",
        alt="Salt at the top. On the left the way with electricity: a cell gives chlorine, caustic soda and hydrogen. On the right the way with limestone: the ring of ammonia gives soda ash and calcium chloride. In the middle what is left over: calcium chloride in water today, hydrogen chloride and calcium sulfide in the way of Leblanc, mercury in the old cells.")
def f(c):
    page(c, FULL, H)
    unit(c, 6.73, 7.35, "salt", w=2.0, h=0.8, colour=SALT_INK, strong=True)
    arrow(c, [(5.7, 7.35), (2.6, 7.35), (2.6, 6.0)], colour=SALT_INK)
    arrow(c, [(7.75, 7.35), (10.9, 7.35), (10.9, 6.0)], colour=SALT_INK)
    unit(c, 2.6, 5.5, "a cell with a wall", w=3.8, h=0.9, colour=ENERGY)
    unit(c, 10.9, 5.5, "a ring of ammonia", w=3.8, h=0.9, colour=ROUND)
    words(c, 1.3, 6.7, "electricity", colour=ENERGY)
    words(c, 12.15, 6.7, "limestone", colour=MASS)
    for x, name, ink in ((0.95, "chlorine", CHLORINE_INK), (2.6, ["caustic", "soda"], SODA_INK), (4.2, "hydrogen", HYDROGEN_INK)):
        arrow(c, [(x, 4.95), (x, 4.1)], colour=ink)
        words(c, x, 3.65, name, colour=ink)
    arrow(c, [(10.9, 4.95), (10.9, 4.1)], colour=SODA_INK)
    words(c, 10.9, 3.65, "soda ash", colour=SODA_INK)
    panel(c, 5.05, 1.2, 8.75, 5.0, GONE, 0.95)
    words(c, 6.9, 4.65, "left over", colour=GONE)
    words(c, 6.9, 3.75, ["calcium chloride", "of the ring"])
    words(c, 6.9, 2.75, ["acid gas, black heaps", "of Leblanc"])
    words(c, 6.9, 1.75, ["mercury", "of the old cells"])
    arrow(c, [(9.6, 4.95), (9.6, 3.75), (8.85, 3.75)], colour=GONE)
    words(c, 2.6, 2.4, ["1 to 1.128 to 0.028", "by mass, always"])
    words(c, 10.95, 2.4, ["ammonia comes back,", "a third is dug instead"])
    words(c, 2.6, 1.3, "2.19 V at least, about 3 in use", colour=GREY)
    says(c, 13.3, 0.35, "drawn")
