"""O3, Chapter 12: aspirin helps itself."""

from _o3_12_draw import FULL, page, CENTRE, lines, molecules, OUT, state, words, figure


@figure("o3-12-aspirin-helps-itself", size=(FULL, 3.55), aspect="auto", kind="mechanism",
        alt="Two rows with curved arrows. Above, the carboxylate group of aspirin attacks the carbon atom of the ester beside "
            "it, and a ring of six closes. Below, a water molecule attacks this carbon atom, and at the same time the "
            "carboxylate group takes a proton from the water.")
def aspirin_helps_itself(c):
    page(c, FULL, 3.55)
    up, down = molecules.mechanism("mechanisms/aspirin-neighbour-attacks.yaml"), molecules.mechanism("mechanisms/aspirin-neighbour-takes-a-proton.yaml")
    for record, y, title, ink, talk in ((up, 6.55, "the neighbour attacks by itself", OUT, ["A ring closes. Its new", "oxygen atom can end up", "in the large piece."]),
                                        (down, 2.1, "the neighbour holds the door for the water", CENTRE, ["The new oxygen atom", "ends up in the small", "piece."])):
        words(c, 0.25, y + 2.1, title, ink, pos="right")
        a, _ = state(c, record, 1, 0.3, y, bond=0.76)
        x = molecules.reaction_arrow(c, (a.box[2] + 0.2, y), "->", 0.95)[2]
        state(c, record, 2, x + 0.25, y, bond=0.76)
        lines(c, 10.0, y, talk, pos="right")
    c.segment((0.25, 4.45), (13.4, 4.45), color="light", width=0.8)
