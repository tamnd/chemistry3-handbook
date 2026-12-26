"""S15, Chapter 5, fig:pct-page-to-keep. From the formula to the slip and back, and on to the molecule."""

from _s15 import BUILDS, MARK, box, link, page
from _s15_05 import words

from chb.figlib import FULL, figure


@figure("s15-05-summary-both-ways", size=(FULL, 2.7), kind="map",
        alt="A map. Upper road from the formula to the slip: take one mole, then divide by the whole mole. Lower road from the slip back: take 100 g, divide by the tile, divide by the smallest, look for whole numbers. "
            "From the formula an arrow with the words molar mass goes up to the formula of the molecule.")
def f(c):
    page(c, FULL, 2.7)
    formula = box(c, 1.5, 2.9, 2.3, 1.1, ["simplest", "formula"], colour=MARK, strong=True)
    slip = box(c, 12.0, 2.9, 2.2, 1.1, ["slip", r"with \%"], colour=MARK, strong=True)
    molecule = box(c, 1.5, 5.8, 2.3, 1.1, ["formula of", "the molecule"], colour=BUILDS)
    mole = box(c, 7.1, 4.8, 3.5, 1.1, ["grams of each", "element in one mole"])
    link(c, formula, mole)
    words(c, 4.75, 3.35, "take one mole", color="mutedtext")
    link(c, mole, slip)
    words(c, 11.2, 4.45, "divide by the whole", color="mutedtext")
    link(c, formula, molecule)
    words(c, 1.7, 4.95, ["how many times?", "The molar mass says it."], pos="right", gap=0, color="mutedtext")
    grams = box(c, 9.6, 1.0, 1.9, 0.8, "grams")
    moles = box(c, 6.75, 1.0, 1.9, 0.8, "moles")
    ratio = box(c, 3.9, 1.0, 1.9, 0.8, "ratio")
    link(c, slip, grams, "100 g", -1)
    link(c, grams, moles)
    link(c, moles, ratio)
    link(c, ratio, formula)
    words(c, 8.17, 2.1, ["divide by", "the tile"], color="mutedtext")
    words(c, 5.33, 2.1, ["divide by", "the smallest"], color="mutedtext")
    words(c, 1.25, 1.35, ["look for", "whole numbers"], color="mutedtext")
