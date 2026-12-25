"""O3, Chapter 12: neighbour holds the place."""

from _o3_12_draw import FULL, page, molecules, state, words, figure


@figure("o3-12-neighbour-holds-the-place", size=(FULL, 2.0), aspect="auto", kind="mechanism",
        alt="Three structures with curved arrows. The oxygen atom of the ethanoate group attacks the carbon atom beside it "
            "from behind, and bromide leaves. A ring of five with a positive charge bridges both carbon atoms. An ethanoate "
            "ion attacks one of them from behind, and the product has its two groups on opposite sides, as at the start.")
def neighbour_holds_the_place(c):
    page(c, FULL, 2.0)
    record = molecules.mechanism("mechanisms/ring-neighbour-holds-the-place.yaml")
    x = 0.15
    for k in (1, 2, 3):
        d, _ = state(c, record, k, x, 2.75, bond=0.7)
        if k < 3:
            x = molecules.reaction_arrow(c, (d.box[2] + 0.12, 2.75), "->", 0.8)[2] + 0.12
    for u, t in ((1.9, "first turn"), (6.6, "the bridge, second turn"), (11.6, "two turns make none")):
        words(c, u, 0.45, t, "mutedtext")
