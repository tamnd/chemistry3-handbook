"""F6, Chapter 10, fig:dye-violet. A violet skein from the dye collection in Dresden, a photograph with its author and licence."""

from _f6_10 import GREY, figure, say

from chb.figlib import photo

SKEIN = photo.read("photos/mauvein-skein-dresden")
WIDTH = 0.6 * 5.3


@figure("f6-10-violet-on-silk", size=(WIDTH, 2.1), aspect="auto", kind="photograph", alt="A skein of shiny violet thread, tied at two places with white thread, on a card of brown paper. Under it stands in handwriting the word Mauvein.")
def skein(c):
    photo.show(c, SKEIN, width=8.0, bar=False, credit=False)
    say(c, 0, -4.9, "Photograph: JWBE, Wikimedia Commons, CC0 1.0", pos="right", color=GREY)
