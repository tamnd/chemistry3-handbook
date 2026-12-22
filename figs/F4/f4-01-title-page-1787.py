"""F4, Chapter 1, fig:nam-title. The title page of the Méthode of 1787, with four notes."""

from _f4_names import MARK, STRUT, page

from chb.figlib import WIDE, figure, photo

NOTES = ((0.93, "method of", "chemical naming"), (0.685, "its four authors,", "Lavoisier is the second"), (0.51, "and new signs, by", "two other men"),
         (0.075, "1787 in Roman", "numerals"))


@figure("f4-01-title-page-1787", size=(WIDE, 3.6), aspect="auto", kind="photograph",
        alt="The printed title page: Methode de nomenclature chimique, proposed by de Morveau, Lavoisier, Bertholet and de "
            "Fourcroy, with new signs by Hassenfratz and Adet. Paris, Cuchet, M. DCC. LXXXVII. Notes beside it explain the title, "
            "the authors, the signs and the year.")
def title_page_1787(c):
    page(c, WIDE, 3.6)
    img = photo.read("photos/methode-1787-title")
    h = 9.0
    w = h * img.width / img.height
    photo.show(c, img, w, at=(0.1, 9.08), credit=False)
    for share, a, b in NOTES:
        y = 0.08 + h * share
        c.segment((w + 0.15, y), (w + 0.75, y), color=MARK, width=1.0)
        c.text((w + 0.9, y + 0.22), STRUT + a, pos="right", gap=0, color=MARK)
        c.text((w + 0.9, y - 0.24), STRUT + b, pos="right", gap=0, color=MARK)
