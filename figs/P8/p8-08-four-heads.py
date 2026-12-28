"""P8, Chapter 8: four surfactants with one tail of 12 carbons and four heads."""

from _p8_08 import FULL, GREY, TAIL, figure, head, page, sign, tail, words

ROWS = [(-1, "anionic", r"$\mathrm{{-}OSO_3^{\,-}}$", "a minus", 1, "sodium"),
        (1, "cationic", r"$\mathrm{{-}N(CH_3)_3^{\,+}}$", "a plus", -1, "chloride"),
        ("both", "amphoteric", r"$\mathrm{{-}N(CH_3)_2^{\,+}{-}CH_2{-}COO^-}$", "one of each", 0, ""),
        (0, "nonionic", "a sugar", "no charge", 0, "")]


@figure("p8-08-four-heads", size=(FULL, 3.0), kind="structure",
        alt="Four rows. Each has the same yellow tail of 12 carbons and another red head. Anionic: a sulfate with a minus and a sodium ion "
            "beside it. Cationic: a nitrogen with three methyl groups and a plus, with a chloride ion beside it. Amphoteric: a betaine "
            "with a plus and a minus. Nonionic: a sugar with no charge.")
def four(c):
    page(c, FULL, 3.0)
    for k, (charge, family, formula, says_, ion, name) in enumerate(ROWS):
        y = 6.75 - 1.75 * k
        words(c, 0.15, y, family, pos="right", gap=0)
        tail(c, (5.75, y), 180, 3.3, 12, 0.13, TAIL, 2.0)
        head(c, (6.1, y), 0.36, charge)
        words(c, 6.75, y + 0.02, formula, pos="right")
        words(c, 13.3, y, says_, pos="left", gap=0, colour="mutedtext")
        if ion:
            c.circle((6.1, y - 0.72), 0.17, fill="white", color=GREY, width=1.0)
            sign(c, (6.1, y - 0.72), 0.09, ion, GREY)
            words(c, 6.38, y - 0.72, name, pos="right", colour="mutedtext")
        if k < 3:
            c.segment((0.1, y - 1.08), (13.36, y - 1.08), color="light", width=0.6)
