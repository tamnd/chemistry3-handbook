"""P2, Chapter 7, fig:cat-three-views-peroxide. Foam, the molecules around an enzyme, and the equation with the catalyst."""

from _p2_07 import SHAPES, YEAST, blob, glass

from chb.figlib import FILL, FULL, figure, tint
from chb.figlib import chem as ch

LEFT, RIGHT = {"H2O2": 2}, {"H2O": 2, "O2": 1}
R_ATOM = 0.5
# Each particle: species, place, turn. Four peroxide molecules have come, two of them have fallen apart.
BOX = (("H2O2", (1.6, 7.9), 20), ("H2O2", (2.3, 4.9), -50), ("H2O", (8.6, 7.6), 10), ("H2O", (8.3, 1.9), 200),
       ("O2", (7.4, 4.9), 60))


@figure("p2-07-three-views-peroxide", size=(FULL, 2.3), panels=3, kind="three-views",
        alt="Three panels. What you see: a glass with foam above a clear liquid, and yeast on the floor. What the "
            "particles do: two molecules of hydrogen peroxide come to a large brown body, the catalyst, and two water "
            "molecules and one oxygen molecule leave it. What the symbols say: 2 H2O2 give 2 H2O and O2, with the word "
            "catalase over the arrow.")
def three_views_peroxide(see, do, symbols):
    ch.conserved(LEFT, RIGHT)
    drawn = {s: sum(1 for b in BOX if b[0] == s) for s in ("H2O2", "H2O", "O2")}
    assert drawn == {**LEFT, **RIGHT}
    ch.three_views(see, do, symbols, height=9.6)
    glass(see, 2.9, 0.7, 4.2, 7.6, 0.33, foam=0.5, bubbles=12, seed=4, yeast=True)
    do.path(blob(5.0, 4.9, 3.0, 4.6, seed=6), closed=True, color=YEAST, width=0.9, fill=tint(YEAST, 0.7), layer=FILL)
    for species, p, turn in BOX:
        ch.molecule(do, p, species, r=R_ATOM, turn=turn, shapes=SHAPES)
    do.arrow((2.7, 7.2), (3.4, 6.6), color="muted")
    do.arrow((6.6, 6.4), (7.5, 7.1), color="muted")
    do.arrow((6.4, 2.9), (7.3, 2.2), color="muted")
    symbols.label((5, 7.4), ch.terms(LEFT), pos="center")
    symbols.arrow((5, 6.6), (5, 3.9))
    symbols.text((5.3, 5.3), "catalase", pos="right", color=YEAST)
    symbols.label((5, 3.0), ch.terms(RIGHT), pos="center")
