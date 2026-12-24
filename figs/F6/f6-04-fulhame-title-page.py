"""F6, Chapter 4, fig:phg-fulhame-title. The title page of An Essay on Combustion, London 1794, from the Wellcome Collection."""

from _f6_04 import figure, page, photo

COLOURS = "real"


@figure("f6-04-fulhame-title-page", size=(3.18, 3.6), aspect="auto", kind="photograph",
        alt="The title page of an old book: An Essay on Combustion, with a view to a new art of dying and painting, wherein the "
            "phlogistic and antiphlogistic hypotheses are proved erroneous. By Mrs. Fulhame. London: printed for the author, by J. "
            "Cooper, Bow Street, Covent Garden, and sold by three booksellers. 1794. Entered at Stationers Hall.")
def fulhame_title_page(c):
    page(c, 3.18, 3.6)
    w = 9.1 * 740 / 1300
    photo.show(c, photo.read("photos/fulhame-1794-title"), w, ((2.54 * 3.18 - w) / 2, 9.12), credit=False)
