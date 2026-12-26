"""O2, Chapter 13, fig:sug-check-rim. Three chairs for the check question: β-talose, β-glucose and β-galactose."""

from _o2_13 import Chair, page, panel, tag

from chb.figlib import FULL, figure

H = 1.5


@figure("o2-13-check-count-the-rim", size=(FULL, H), aspect="auto", kind="structure",
        alt="Three chairs, A, B and C, each with the oxygen atom at the back right and a CH2OH at the back left. In A the OH groups of carbon 2 and carbon 4 stand up. In B no group stands up. In C the OH of carbon 4 stands up.")
def check(c):
    page(c, FULL, H)
    for n, (sugar, letter) in enumerate((("tal", "A"), ("glc", "B"), ("gal", "C"))):
        x = 2.25 + 4.48 * n
        panel(c, x - 2.2, 0.05, x + 2.2, 3.75)
        Chair(c, x + 0.05, 1.75, sugar, "b", 1.05, mark=False)
        tag(c, letter, x - 1.95, 3.45)
