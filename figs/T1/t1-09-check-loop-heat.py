"""T1, Chapter 9, check question of Section 5. The ammonia loop with four places marked, and no arrow of heat."""

from _t1_09 import ENERGY, FULL, GONE, MASS, METAL, ROUND, arrow, figure, page, rect, tint, words

H = 2.3


@figure("t1-09-check-loop-heat", size=(FULL, H), kind="drawing",
        alt="The ammonia loop as boxes with four places marked by letters. A at the mixer, where fresh gas meets the gas that goes round. B at the reactor. C at the cooler, where the ammonia becomes liquid. D at the small stream that leaves for good, the purge. No arrow of heat is drawn.")
def way(c):
    page(c, FULL, H)
    y = 2.4
    for x, w, name, letter in ((3.0, 1.8, "mixer", "A"), (6.7, 2.2, "reactor", "B"), (10.4, 1.8, "cooler", "C")):
        rect(c, x - w / 2, y - 0.65, x + w / 2, y + 0.65, width=1.3, fill=tint(METAL, 0.8))
        words(c, x, y, name)
        c.circle((x, y - 1.25), 0.33, color=ENERGY, width=1.2, fill="white")
        words(c, x, y - 1.25, letter, colour=ENERGY)
    arrow(c, [(0.4, y), (2.05, y)], "mass")
    words(c, 1.2, y + 0.3, "N₂, H₂", colour=MASS)
    arrow(c, [(3.95, y), (5.55, y)], "mass")
    arrow(c, [(7.85, y), (9.45, y)], "mass")
    arrow(c, [(11.35, y), (13.1, y)], "mass")
    words(c, 12.3, y + 0.3, "NH₃", colour=MASS)
    arrow(c, [(10.4, y + 0.7), (10.4, 4.5), (3.0, 4.5), (3.0, y + 0.75)], "round")
    words(c, 6.7, 4.8, "round again", colour=ROUND)
    arrow(c, [(10.4, 4.5), (12.0, 4.5)], "gone")
    words(c, 11.3, 4.85, "purge", colour=GONE)
    c.circle((12.55, 4.5), 0.33, color=ENERGY, width=1.2, fill="white")
    words(c, 12.55, 4.5, "D", colour=ENERGY)
