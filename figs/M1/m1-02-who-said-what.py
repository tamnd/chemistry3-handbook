"""M1, Chapter 2, fig:gnt-who. Names, claims and what became of them."""

from _m1_02 import CHAIN, FULL, SMALL, bold, figure, page, table

ROWS = [[bold("who"), bold("the claim"), bold("what became of it")],
        [["Karrer, Bergmann,", "Pummerer, Hess"], ["The particles are crowds", "of small molecules."], ["It was given up."]],
        [["Staudinger"], ["Ordinary bonds hold", "one long molecule."], ["It held."]],
        [["Meyer and Mark"], ["Long chains lie in bundles,", "and a bundle is a particle."], ["The chains held. In a thin", "solution they swim one by one."]],
        [["Haworth, Freudenberg"], ["In cellulose ring after ring", "is tied to a chain."], ["It held."]],
        [["Svedberg"], ["A protein has one size."], ["It held for haemoglobin", "and many others."]],
        [["Carothers"], ["A giant can be built", "from known parts."], ["It held: Chapter 4."]]]


@figure("m1-02-who-said-what", size=(FULL, 3.1), aspect="auto", kind="story",
        alt="A table with six rows. Karrer, Bergmann, Pummerer and Hess: crowds of small molecules, given up. Staudinger: one long molecule, held. Meyer and Mark: chains in bundles, the chains held. Haworth and Freudenberg: rings tied to a chain, held. Svedberg: a "
            "protein has one size, held. Carothers: a giant can be built, held.")
def who(c):
    page(c, FULL, 3.1)
    table(c, 0.1, 7.75, [3.95, 4.75, 4.55], ROWS, [0.6, 1.15, 1.15, 1.15, 1.15, 1.15, 1.15], inks=["ink", SMALL, CHAIN])
