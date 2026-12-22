"""P1, Chapter 11, fig:sha-turn-and-guess. One molecule from three sides. The still picture of interactive/turn-and-guess."""

from chb.figlib import FULL, domains, figure, molecules

MOL = molecules.structure("structures/chlorine-trifluoride.yaml")


@figure("p1-11-turn-and-guess", size=(FULL, 1.8), panels=3, share=False, kind="molecule-3d",
        alt="One molecule with a green ball in the middle and three light balls, seen from three sides. From the first side "
            "it looks like the letter T, from above and beside it like three arms in space, and from the "
            "end of one bar like a straight line with two balls.")
def turn_and_guess(*panels):
    for c, (turn, tilt) in zip(panels, ((0, 0), (55, 25), (90, 0)), strict=True):
        domains.molecule(c, MOL, turn=turn, tilt=tilt, scale=0.75, lobes=())
