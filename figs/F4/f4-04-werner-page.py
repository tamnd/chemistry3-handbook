"""F4, Chapter 4, fig:cpx-page. Two tables of the paper of Werner and Miolati, 1894, from a scan of page 511."""

from chb.figlib import WIDE, figure, photo

COLOURS = "real"


@figure("f4-04-werner-page", size=(WIDE, 2.55), aspect="equal", kind="photograph",
        alt="A piece of a printed page in German with two tables. Luteokobaltchlorid, Co(NH3)6 in round brackets, then Cl3: "
            "at 1000 the values 430.1 and 433.2 with the mean 431.6. Chloropurpureokobaltchlorid, Co with Cl and (NH3)5 in "
            "round brackets, then Cl3: at 1000 the values 260.3 and 262.3 with the mean 261.3.")
def werner_page(c):
    photo.show(c, photo.read("photos/werner-miolati-1894-p511"), width=10.4)
