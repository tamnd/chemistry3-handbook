"""F6, Chapter 3, fig:scp-photo. Page 354 of The Sceptical Chymist, second edition, 1680."""

from _f6_03 import SOURCE, WIDE, canvas, figure, mid

from chb.figlib import photo

COLOURS = "real"
WIDTH, HEIGHT = 715, 1240                            # pixels of the picture
S = 4.8 / WIDTH                                      # centimetres for one pixel


@figure("f6-03-page-354", size=(WIDE, 3.6), aspect="auto", kind="photograph",
        alt="A printed page of brown paper with the number 354 and the words The Sceptical at the top. In the ninth line a sentence begins: And, to prevent mistakes, I must advertize You. "
            "It ends fifteen lines later with the words is the thing I now question. At the foot stands the single word of.")
def old_page(c):
    canvas(c, WIDE, 3.6)
    top = 8.8
    photo.show(c, photo.read("photos/boyle-1680-page-354"), 4.8, (0.05, top), credit=False)
    for y, words in ((400, ["Here the sentence", "begins."]), (935, ["Here it ends."]), (1200, ["the first word of", "the next page"]), (50, ["number of the page"])):
        v = top - S * y
        c.path([(6.3, v), (4.92, v)], color=SOURCE, width=1.4, arrow="->")
        mid(c, 6.45, v, words, pos="right", color=SOURCE)
