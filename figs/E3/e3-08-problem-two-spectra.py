"""E3, Chapter 8. Problem: two pigments of a leaf, measured."""

from _e3_08 import COMPUTED, FULL, INK, figure, graph, np, page, spectra, words


@figure("e3-08-problem-two-spectra", size=(FULL, 2.8), aspect="auto", kind="spectrum",
        alt="Two curves of absorbed light from 380 to 700 nm, each with its highest point at 1. A has a tall narrow band at "
             "428 nm and a second one at 660 nm. B has a wide band between 400 and 500 nm with tops at 450 and 478 nm, and "
             "nothing above 540 nm.")
def problem_two_spectra(c):
    page(c, FULL, 2.8)
    nm, (a, b) = spectra(("chlorophyll_a", "beta_carotene"))
    f = graph(c, (380, 700), (0, 1.08), (1.0, 1.15, 13.1, 6.2), (400, 450, 500, 550, 600, 650, 700), (0, 0.5, 1), "wavelength / nm", "light taken up, highest point = 1", yl=("0", "0.5", "1"))
    for y, color, name, at in ((a, INK, "A", (417, 0.9)), (b, COMPUTED, "B", (492, 0.88))):
        f.trace(np.array(nm), np.array(y) / max(y), color, 1.9)
        words(c, *f.P(at), name, color=color)
    words(c, *f.P((671, 0.7)), "A")
