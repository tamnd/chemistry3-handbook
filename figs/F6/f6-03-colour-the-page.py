"""F6, Chapter 3, fig:scp-colour. Eight pieces from the speech of Themistius, pages 21 and 22, with the letters done, seen, thought.
The interactive twin is interactive/colour-the-page."""

from _f6_03 import FULL, KINDS, W, canvas, figure, key, letter, page

LINES = (("D", "a piece of green-Wood burning in a Chimney"),
         ("S", "the smoke by ascending to the top of the chimney"),
         ("T", "like a River losing it self in the Sea"),
         ("T", "sufficiently manifests to what Element it belongs"),
         ("S", "The water boyling and hissing at the ends of the burning Wood"),
         ("S", "betrayes it self to more then one of our senses"),
         ("S", "the ashes by their weight, their firiness, and their dryness"),
         ("T", "put it past doubt that they belong to the Element of Earth"))


@figure("f6-03-colour-the-page", size=(FULL, 2.5), aspect="auto", kind="drawing",
        alt="An old page with eight pieces from a speech on green wood in a chimney, each with a letter. The burning wood is done. The rising smoke, the hissing water, the senses and the heavy dry ashes are seen. "
            "Like a river in the sea, to what element it belongs, and past doubt are thought.")
def speech(c):
    canvas(c, FULL, 2.5)
    at = page(c, 1.0, 0.75, W - 0.1, 6.25, [words for _, words in LINES], "Boyle, pages 21 and 22: Themistius speaks",
              [(k, KINDS[kind][0]) for k, (kind, _) in enumerate(LINES, 1)], lead=0.53)
    for k, (kind, _) in enumerate(LINES, 1):
        letter(c, 0.5, at[k], kind)
    key(c, 3.6, 0.3)
