"""A2, Chapter 3, fig:twp-crowd. The molecules of one bottle fall into two columns by their mass."""

from _a2_03 import FULL, GREY, STRUT, balls, bottle, figure, page


@figure("a2-03-one-bottle-many-weights", size=(FULL, 2.75), aspect="auto", kind="particles",
        alt="On the left a closed steel bottle with a round window in front of it that shows ten molecules of bromomethane, "
            "five of them with a dark ring. An arrow leads to an axis with two columns: eight molecules without a ring at 94 "
            "and eight with a ring at 96.")
def one_bottle_many_weights(c):
    page(c, FULL, 2.75)
    bottle(c, 1.5, 0.75, 2.2, 5.3)
    c.circle((4.05, 3.3), 2.0, n=70, color="ink", width=1.0, fill="white")
    c.segment((2.0, 3.6), (2.25, 4.15), color=GREY, width=0.8)
    c.segment((2.0, 3.0), (2.25, 2.45), color=GREY, width=0.8)
    spots = ((3.0, 4.2), (4.1, 4.65), (5.0, 4.15), (2.75, 3.25), (3.75, 3.6), (4.85, 3.2), (3.1, 2.3), (4.05, 2.65), (4.95, 2.25), (4.0, 1.75))
    for k, (x, y) in enumerate(spots):
        balls(c, "bromomethane", x, y, 0.2, turn=15, tilt=20, heavy=k in (1, 3, 5, 7, 9), spin=47 * k)
    c.arrow((6.4, 3.3), (7.7, 3.3), color="ink", width=1.6)
    c.segment((8.0, 0.95), (13.2, 0.95), color="ink", width=0.8)
    for x, words, heavy in ((9.4, "94", False), (11.8, "96", True)):
        c.tick((x, 0.95), (0, 1), length=5)
        c.text((x, 0.55), STRUT + words)
        for k in range(8):
            balls(c, "bromomethane", x, 1.36 + 0.66 * k, 0.17, tilt=20, heavy=heavy)
    c.text((10.6, 0.3), STRUT + "$m/z$")
    c.text((1.5, 0.33), STRUT + "one bottle")
