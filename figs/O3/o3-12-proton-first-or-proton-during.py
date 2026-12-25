"""O3, Chapter 12: proton first or proton during."""

from _o3_12_draw import FULL, page, ACID, FREE, molecules, state, words, figure


@figure("o3-12-proton-first-or-proton-during", size=(FULL, 3.5), aspect="auto", kind="mechanism",
        alt="Two rows of structures with curved arrows. Above, an acetal takes a proton from an oxonium ion in a fast "
            "equilibrium, and then the bond between carbon and the oxygen atom with the proton breaks slowly. Below, the "
            "double bond of alpha-methoxystyrene takes a proton from ethanoic acid in the slow step itself.")
def proton_first_or_proton_during(c):
    page(c, FULL, 3.5)
    up, down = molecules.mechanism("mechanisms/acetal-first-the-proton.yaml"), molecules.mechanism("mechanisms/methoxystyrene-takes-a-proton.yaml")
    words(c, 0.2, 8.6, "the proton first, then the slow step", FREE, pos="right")
    a, _ = state(c, up, 1, 0.25, 6.75, bond=0.86)
    x = molecules.reaction_arrow(c, (a.box[2] + 0.2, 6.55), "<=>", 0.95, above="fast")[2]
    b, _ = state(c, up, 2, x + 0.25, 6.6, bond=0.86)
    x = molecules.reaction_arrow(c, (b.box[2] + 0.25, 6.55), "->", 1.15, above="slow")[2]
    state(c, up, 3, x + 0.25, 6.6, bond=0.86)
    c.segment((0.2, 4.75), (13.4, 4.75), color="light", width=0.8)
    words(c, 0.2, 4.35, "the proton during the slow step", ACID, pos="right")
    a, _ = state(c, down, 1, 0.25, 2.2, bond=0.86)
    x = molecules.reaction_arrow(c, (a.box[2] + 0.2, 2.2), "->", 1.05, above="slow")[2]
    state(c, down, 2, x + 0.2, 2.2, bond=0.86)
