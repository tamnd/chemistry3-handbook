"""E3, Chapter 8. Measured bands of rows of different length."""

from _e3_08 import FULL, GREY, MEASURED, ORANGE, dashed, dot, figure, graph, page, words


@figure("e3-08-length-and-colour", size=(FULL, 2.8), aspect="auto", kind="graph",
        alt="The wavelength of the absorption band against the number of double bonds in the row. The points rise from 217 nm "
             "for 2 double bonds over 369 nm for 6 to 451 nm for 11 and 504 nm for 15. A dashed line at 400 nm marks where "
             "colour begins. The first five points lie below it.")
def length_and_colour(c):
    page(c, FULL, 2.8)
    f = graph(c, (0, 16), (200, 520), (1.3, 1.15, 13.0, 6.2), range(0, 17, 2), (200, 300, 400, 500), "double bonds in the row", "wavelength of the band / nm")
    for n, nm in {2: 217, 3: 260, 4: 302, 5: 346, 6: 369, 11: 451, 12: 475, 15: 504}.items():
        dot(c, f.P((n, nm)), "full", ORANGE if n == 11 else MEASURED)
    dashed(c, f.P((0, 400)), f.P((16, 400)), GREY)
    words(c, *f.P((0.3, 420)), "the eye sees a colour", pos="right")
    words(c, *f.P((15.7, 380)), "ultraviolet, looks clear", pos="left", color="mutedtext")
    words(c, *f.P((11.2, 430)), "beta-carotene", pos="right", color=ORANGE)
