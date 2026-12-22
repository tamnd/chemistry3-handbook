"""F4, Chapter 1, fig:nam-list. The vitriols on page 142 of the Méthode of 1787, with the old names left and the new ones right."""

from _f4_names import page

from chb.figlib import WIDE, figure, photo


@figure("f4-01-list-page-1787", size=(WIDE, 3.6), aspect="auto", kind="photograph",
        alt="A cut from a printed page of 1787 in two columns. Left are old names that begin with Vitriol: ammoniacal, blanc, bleu, "
            "calcaire, d'antimoine, d'argent, and more. Right are the new names, and each one begins with Sulfate: Sulfate de zinc, "
            "Sulfate de cuivre, Sulfate de chaux, and more.")
def list_page_1787(c):
    page(c, WIDE, 3.6)
    img = photo.read("photos/methode-1787-vitriols")
    h = 8.3
    photo.show(c, img, h * img.width / img.height, at=(0.9, 9.1), credit=False)
    c.text((0.9, 0.4), r"\strut Page 142. Public domain.", pos="right", gap=0, color="mutedtext")
