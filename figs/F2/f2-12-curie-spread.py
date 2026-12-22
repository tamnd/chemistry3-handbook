"""F2, Chapter 12, fig:nbk-curie-spread. Two pages of a notebook of Marie Curie, with five places that the text speaks about."""

from _f2_12 import number

from chb.figlib import FULL, figure, photo

# places in pixels of the file: the date, the number 1900, the numbers with seconds, the sketch, the cause of the error
SPOTS = [(352, 48), (92, 205), (462, 480), (378, 703), (48, 1102)]


@figure("f2-12-curie-spread", size=(FULL, 3.6), kind="photograph",
        alt="Photograph of an open notebook with squared yellow paper and quick handwriting in black ink, in French. The left page begins with 19 janvier, "
            "1 jour, and has sketches of a box and of two glass tubes with names on their parts, then lines with 2000 and 10 s, 2000 and 40. A second part begins "
            "with 21 janvier and ends with a line in brackets about the cause of an error. The right page has 21 and 22 janv, two more sketches and a "
            "small table with numbers that were written over. Five numbers mark the date, the number 1900, the measured numbers, a sketch and the last line.")
def curie_spread(c):
    p = photo.read("photos/curie-notebook-january")
    placed = photo.show(c, p, 11.6, at=(0, 0))
    for i, at in enumerate(SPOTS):
        number(c, placed.p(at), i + 1, r=0.23)
