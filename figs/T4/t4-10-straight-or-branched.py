"""T4, Chapter 10, fig:ole-straight-or-branched. One propene, two aldehydes, with the new carbon atom marked."""

from _t4_10 import FULL, GOOD, GREY, NEW, arrow, figure, molecule, page, tint, words

H = 2.7


@figure("t4-10-straight-or-branched", size=(FULL, H), kind="drawing",
        alt="Propene on the left, with carbon monoxide and hydrogen on two arrows. Above butanal: the new carbon atom stands at the end of a straight chain. "
            "Below 2-methylpropanal: the new carbon atom stands on the middle carbon atom.")
def views(c):
    page(c, FULL, H)
    molecule(c, 2.0, 3.3, {"1": ("CH2", -1.05, -0.35), "2": ("CH", 0, 0.35), "3": ("CH3", 1.05, -0.35)}, [("1", "2", 2), ("2", "3", 1)], s=1.0, gap=0.3)
    words(c, 2.0, 1.85, "propene")
    words(c, 0.95, 2.45, "end", colour=GREY)
    words(c, 2.0, 4.15, "middle", colour=GREY)
    arrow(c, [(3.7, 3.7), (6.2, 5.0)], colour=NEW, width=1.6)
    arrow(c, [(3.7, 2.9), (6.2, 1.8)], colour=NEW, width=1.6)
    words(c, 4.6, 5.0, r"$\mathrm{CO}+\mathrm{H_2}$", colour=NEW)
    words(c, 4.6, 1.75, r"$\mathrm{CO}+\mathrm{H_2}$", colour=NEW)
    at = molecule(c, 10.0, 5.0, {"n": ("CH", 1.5, 0.35), "1": ("CH2", 0.45, -0.35), "2": ("CH2", -0.65, 0.35), "3": ("CH3", -1.75, -0.35), "o": ("O", 2.5, -0.25)},
                  [("n", "1", 1), ("1", "2", 1), ("2", "3", 1), ("n", "o", 2)], ink={"n": NEW, "o": NEW}, s=1.0, gap=0.3)
    c.circle(at["n"], 0.36, n=40, color=NEW, width=1.0, fill=tint(NEW, 0.88), layer=1)
    words(c, 9.8, 6.35, "butanal: straight", colour=GOOD)
    at = molecule(c, 9.6, 1.75, {"2": ("CH", 0, -0.2), "1": ("CH3", -1.1, -0.75), "3": ("CH3", 1.1, -0.75), "n": ("CH", 0, 0.95), "o": ("O", 1.0, 1.35)},
                  [("2", "1", 1), ("2", "3", 1), ("2", "n", 1), ("n", "o", 2)], ink={"n": NEW, "o": NEW}, s=1.0, gap=0.36)
    c.circle(at["n"], 0.36, n=40, color=NEW, width=1.0, fill=tint(NEW, 0.88), layer=1)
    words(c, 9.6, 0.4, "2-methylpropanal: branched", colour=GOOD)
    words(c, 9.1, 2.7, "the new carbon", pos="left", colour=NEW)
