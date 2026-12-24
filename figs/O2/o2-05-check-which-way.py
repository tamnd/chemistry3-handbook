"""O2, Chapter 5, fig:acy-check-way. Four aims for question 1: acid or base?"""

from _o2_05 import panel, page, shape, way, words

from chb.figlib import FULL, figure

H = 3.3
ROWS = (("1", ("acetic-acid", "ethanol"), "much of the ester"), ("2", ("ethyl-acetate",), "all of the alcohol out of it"),
        ("3", ("ethyl-acetate",), "the acid itself, not its salt"), ("4", ("ethyl-acetate", "methanol"), "another alcohol part in the ester"))


@figure("o2-05-check-which-way", size=(FULL, H), aspect="auto", kind="structure",
        alt="Four rows. One: acetic acid and ethanol in the flask; the aim is much of the ester. Two: ethyl acetate; the aim is all of the alcohol out of it. Three: ethyl acetate; "
            "the aim is the acid itself and not its salt. Four: ethyl acetate and methanol; the aim is another alcohol part in the ester.")
def aims(c):
    page(c, FULL, H)
    words(c, 3.3, 8.05, "in the flask at the start", "muted")
    words(c, 9.4, 8.05, "the aim", "muted")
    for k, (n, start, aim) in enumerate(ROWS):
        y = 6.95 - 1.92 * k
        panel(c, 0.1, y - 0.86, 13.36, y + 0.86, "muted", 0.95)
        words(c, 0.5, y, r"\textbf{" + n + "}")
        if len(start) == 1:
            shape(c, start[0], 3.3, y, bond=0.62)
        elif start[1] == "methanol":
            shape(c, start[0], 2.4, y, bond=0.62)
            words(c, 4.0, y, "+")
            words(c, 5.0, y, r"$\mathrm{CH_3OH}$")
        else:
            shape(c, start[0], 2.2, y, bond=0.62)
            words(c, 3.6, y, "+")
            shape(c, start[1], 4.8, y, bond=0.62)
        way(c, 6.05, y, 0.8, "accent")
        words(c, 7.2, y, aim, pos="right")
        words(c, 13.0, y, "?", "accent")
