"""S1, Chapter 9, fig:grn-sand-salt-sugar. Sand, salt and sugar in a hand lens."""

from _s1 import Art, box, lens, page
from _s1_09 import heap, view

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("s1-09-sand-salt-sugar", size=(FULL, 2.9), kind="drawing",
        alt="Three small heaps on dark paper, and above each heap a hand lens shows its grains. The grains of sand are like small round stones. The grains "
            "of salt are like small white boxes. The grains of sugar are clear blocks with many corners, larger than the grains of salt.")
def sand_salt_sugar(c):
    page(c, FULL, 2.9)
    a = Art(c)
    for k, (what, n, size) in enumerate((("sand", 11, 0.8), ("salt", 15, 0.68), ("sugar", 10, 0.86))):
        x = 2.2 + 4.5 * k
        a.shape(box(x - 2.05, 0.95, x + 2.05, 2.3, 0.1), "#4A4F5C", "#2B2B33", 1.0)
        heap(Art(c, (x - 0.55, 1.25)), what, 0.85, seed=k + 2)
        a.word((x, 0.45), what)
        p = (x - 0.1, 5.15)
        view(c, p, 1.75, what, n, size, seed=4 + k)
        lens(c, p, 1.75, handle=-58)
