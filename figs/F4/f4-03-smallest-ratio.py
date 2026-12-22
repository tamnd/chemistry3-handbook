"""F4, Chapter 3, fig:sal-smallest-ratio. A cell of the crystal of magnesium oxide."""

from chb.figlib import WIDE, crystal, figure


@figure("f4-03-smallest-ratio", size=(WIDE, 2.7), view=(24, 16), kind="crystal",
        alt="A block of the crystal of magnesium oxide, seen from the side. Magnesium ions and oxide ions take turns "
            "along every edge and on every face, like the black and white fields of a board in space. No two ions "
            "stand nearer to each other than the rest, so no pair and no group of four can be told apart.")
def smallest_ratio(c):
    n = crystal.draw(c, crystal.rock_salt("Mg^2+", "O^2-"), r={"Mg^2+": 0.115, "O^2-": 0.14})
    assert n["Mg^2+"] == n["O^2-"] == 4
