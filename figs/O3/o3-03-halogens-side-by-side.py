"""O3, Chapter 3: halogens side by side."""

from _o3_03_draw import FULL, page, EMPTY_INK, end, FULL_INK, words, figure


@figure("o3-03-halogens-side-by-side", size=(FULL, 2.5), aspect="auto", kind="structure",
        alt="1,2-Difluoroethane from the end in two forms. Left, gauche: the two fluorine atoms stand 60 degrees apart, and "
            "each orange C-F bond has a blue C-H bond opposite to it. Right, anti: the two orange C-F bonds stand opposite to "
            "each other.")
def halogens_side_by_side(c):
    page(c, FULL, 2.5)
    end(c, 3.4, 3.7, 60, front=("F", "H", "H"), back=("F", "H", "H"), r=0.6, reach=1.5, inks={("f", 0): EMPTY_INK, ("b", 0): EMPTY_INK, ("b", 1): FULL_INK, ("f", 2): FULL_INK}, thick={("f", 0): 2.4, ("b", 0): 2.4, ("b", 1): 2.4, ("f", 2): 2.4})
    end(c, 10.1, 3.7, 180, front=("F", "H", "H"), back=("F", "H", "H"), r=0.6, reach=1.5, inks={("f", 0): EMPTY_INK, ("b", 0): EMPTY_INK}, thick={("f", 0): 2.4, ("b", 0): 2.4})
    words(c, 3.4, 1.35, "gauche")
    words(c, 10.1, 1.35, "anti")
    words(c, 3.4, 0.8, "each C$-$F has a C$-$H bond opposite", "mutedtext")
    words(c, 10.1, 0.8, "the C$-$F bonds have only each other", "mutedtext")
    words(c, 6.75, 0.25, "blue: lends well; orange: its empty partner lies low", "mutedtext")
