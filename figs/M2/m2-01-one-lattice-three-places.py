"""M2, Chapter 1, fig:cub-one-lattice. The same points of a face-centred lattice, laid on Cl, on Na and between the ions of salt."""

from _m2_01 import FCC, FULL, GREY, THREE, W, Scene, page, panels, words
from chb.figlib import figure

START = ((0.0, 0.0, 0.0), (0.5, 0.0, 0.0), (0.25, 0.25, 0.25))
HEADS = ("points on chloride", "points on sodium", "points on nothing")


@figure("m2-01-one-lattice-three-places", size=(FULL, 2.25), kind="crystal",
        alt="The same piece of salt three times. Fourteen dark points of a face-centred cube sit on the chloride ions in the first picture, on the sodium ions in the second one, and in the empty space between the ions in the third one. The net of the points has the same size and direction each time.")
def f(c):
    page(c, FULL, 2.25)
    x = panels(c, (0.05, 4.52, 8.94, W - 0.05), 0.1, 5.05, HEADS)
    for m, o in zip(x, START, strict=True):
        s = Scene(c, (m, 2.62), 2.15, 17, 12, middle=(0.75, 0.5, 0.5))
        for i in range(4):
            for j in range(3):
                for k in range(3):
                    na = (i + j + k) % 2
                    s.ball((i / 2, j / 2, k / 2), "Na" if na else "Cl", 0.05 if na else 0.075, show="none")
        s.box(o, colour=THREE, width=1.1)
        for p in FCC:
            for d in [(i, j, k) for i in (0, 1) for j in (0, 1) for k in (0, 1)]:
                q = [a + b for a, b in zip(p, d, strict=True)]
                if max(q) <= 1:
                    s.point([a + b for a, b in zip(q, o, strict=True)], 0.075)
        s.paint()
        words(c, m, 0.45, "same net, same steps", GREY)
