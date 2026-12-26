"""M1, Chapter 14: five reports about used plastic."""

from _m1_14 import ONE, page, panel, words

from chb.figlib import FULL, figure

H = 2.2


@figure("m1-14-check-which-way", size=(FULL, H), aspect="auto", kind="drawing",
        alt="Five reports. A: old garden chairs are melted and pressed into flower pots. B: PET and a small alcohol react; the cleaned "
             "pieces become new chains. C: mixed foils go into the fire of a power plant. D: flakes of PET are kept warm as a solid until "
             "the ends of their chains join. E: a carpet of nylon 6 gives back its ring, and new nylon is made from it.")
def reports(c):
    page(c, FULL, H)
    reports = ("Old garden chairs are melted and pressed into flower pots.",
               "PET and a small alcohol react. The cleaned pieces become new chains.",
               "Mixed foils go into the fire of a power plant.",
               "PET flakes are kept warm as a solid. The ends of the chains join.",
               "A nylon 6 carpet gives back its ring. New nylon is made from it.")
    for k, (n, t) in enumerate(zip("ABCDE", reports, strict=True)):
        y = 4.95 - 1.05 * k
        panel(c, 0.2, y - 0.42, 13.2, y + 0.42, ONE, k=0.94)
        c.circle((0.75, y), 0.29, fill="white", color=ONE, width=1.1)
        words(c, 0.75, y, n, ONE)
        words(c, 1.35, y, t, "ink", "right")
