"""S13, Chapter 10, fig:tre-red-cabbage. A photograph: the juice of red cabbage from acid to base."""

from chb.figlib import FULL, figure, photo

TUBES = ((100, 1), (290, 3), (478, 5), (660, 7), (1195, 8), (1370, 9), (1550, 10), (1722, 11), (1876, 13))   # the page of the photograph


@figure("s13-10-red-cabbage-nine-tubes", size=(FULL, 3.55), kind="photograph",
        alt="A photograph of nine glass tubes in white racks, with a coloured liquid in each. From left to right: red, dark pink, purple, dark "
            "blue, dark blue, blue green, green, yellow green, yellow. Under the tubes stand the numbers 1, 3, 5, 7, 8, 9, 10, 11 and 13.")
def tubes(c):
    p = photo.show(c, photo.read("photos/red-cabbage-nine-tubes"), width=11.0, credit=False)
    for x, ph in TUBES:
        p.label((x * 1.2, 1590), str(ph))
