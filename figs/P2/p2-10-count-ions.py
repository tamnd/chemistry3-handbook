"""P2, Chapter 10, fig:sto-count-ions. Four units of a salt one to one and four of a salt one to two."""

from _p2_10 import box, charge, disc, spread

from chb.figlib import FULL, figure

GLASS = (({"Ag+": 4, "Cl-": 4}, "silver chloride", (("Ag+", "4 silver ions, s"), ("Cl-", "4 chloride ions, s")), "s × s"),
         ({"Ca^2+": 4, "F-": 8}, "calcium fluoride", (("Ca^2+", "4 calcium ions, s"), ("F-", "8 fluoride ions, 2s")),
          "s × 2s × 2s"))


@figure("p2-10-count-ions", size=(FULL, 2.5), panels=2, kind="particles",
        alt="Two boxes of the same size. Left, silver chloride: 4 silver ions and 4 chloride ions, product s times s. Right, "
            "calcium fluoride: 4 calcium ions and 8 fluoride ions, product s times 2 s times 2 s.")
def count_ions(*panels):
    for c, (counts, name, words, product), seed in zip(panels, GLASS, (4, 9), strict=True):
        assert charge(counts) == 0
        box(c, 0, 0, 12, 5.4)
        spread(c, counts, 0.1, 0.1, 11.9, 5.3, seed=seed, gap=0.25)
        c.text((6, 6.0), name)
        for k, (ion, w) in enumerate(words):
            disc(c, (0.6, -0.85 - 1.2 * k), ion)
            c.text((1.35, -0.85 - 1.2 * k), w, pos="right", gap=0)
        c.text((9.9, -1.45), product)
        c.view(-0.2, 12.2, -2.7, 6.5)
