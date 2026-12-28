"""T4, Chapter 11, fig:btx-three-rings-three-uses. Benzene, toluene, the xylenes: shares in two liquids, and what they become."""

from _t4_11 import ENERGY, FULL, GREY, MASS, RING, f, figure, hexa, page, tint, words

H = 3.6
CRACK, REFORM = (48, 33, 19), (17, 39, 44)                      # percent of the BTX by mass, wikipediabtx2026
assert sum(CRACK) == sum(REFORM) == 100


@figure("t4-11-three-rings-three-uses", size=(FULL, H), kind="drawing",
        alt="Three columns: benzene, toluene, xylenes, each with its ring. Bars give their shares of BTX in the liquid of a cracker, 48, 33 and 19 percent, and of a reformer, 17, 39 and 44 percent. "
            "Below stands what each becomes.")
def draw(c):
    page(c, FULL, H)
    names = ("benzene", "toluene", "xylenes")
    become = (["polystyrene,", "phenol, nylon"], ["solvent, petrol,", "or back to benzene"], ["bottles and shirts,", "softeners"])
    for k in range(3):
        x = 4.6 + 3.55 * k
        c.rounded_rect(x - 1.65, 0.15, x + 1.65, 8.95, 0.12, color=GREY, width=0.8, fill=tint(GREY, 0.95))
        words(c, x, 8.55, names[k])
        groups = ((), ((90, f("CH3"), "ink"),), ((90, f("CH3"), "ink"),))[k]
        at = hexa(c, x, 6.75, 0.55, groups, turn=30, colour=RING, width=1.7)
        if k == 2:                                                 # the second group has no fixed place
            c.segment((x, 6.75), at(-50, 0.55), color="ink", width=1.2)
            c.text(at(-50, 0.62), f("CH3"), pos="right", gap=0.5)
        for y, share, ink in ((4.5, CRACK, ENERGY), (3.1, REFORM, MASS)):
            w = 2.6 * share[k] / 50
            c.polygon([(x - 1.3, y - 0.24), (x - 1.3 + w, y - 0.24), (x - 1.3 + w, y + 0.24), (x - 1.3, y + 0.24)], fill=tint(ink, 0.5), color=ink, width=0.9)
            words(c, x - 1.3, y + 0.5, rf"{share[k]} \%", pos="right", gap=0)
        words(c, x, 1.15, become[k])
    for y, t in ((4.5, ["from", "the cracker"]), (3.1, ["from", "the reformer"]), (1.15, ["becomes"]), (6.75, ["the ring"])):
        words(c, 1.35, y, t, colour="mutedtext")
