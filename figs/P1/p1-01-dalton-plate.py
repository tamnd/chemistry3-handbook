"""P1, Chapter 1, fig:ato-dalton-plate. The signs of John Dalton, 1808: photos/dalton-plate-4."""

from chb.figlib import FULL, figure, photo


@figure("p1-01-dalton-plate", size=(FULL, 3.45), kind="photograph",
        alt="A yellowed page with circles. Twenty simple elements have a circle each with a mark inside, as a dot for "
            "hydrogen, a black disc for carbon and an empty circle for oxygen. Below are pairs and rows of three.")
def dalton_plate(c):
    p = photo.show(c, photo.read("photos/dalton-plate-4"), width=8.6)
    p.label((66, 788), "water", to=(-0.8, 0))
    p.label((1108, 780), "carbon monoxide", to=(0.8, 0))
    p.label((795, 1000), "carbon dioxide", to=(0.55, 0.52))
