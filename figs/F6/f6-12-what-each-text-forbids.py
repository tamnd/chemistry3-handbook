"""F6, Chapter 12, fig:brd-forbids. Use, making and keeping, in five texts."""

from _f6_12 import FULL, SOURCE, figure, grid, page

NO = ""


@figure("f6-12-what-each-text-forbids", size=(FULL, 2.45), aspect="auto", kind="drawing",
        alt="A table: does the text forbid use, making, keeping? The Hague 1899: use in projectiles, among those who signed; making and keeping empty. The Hague 1907: use of poison and poisoned weapons; making and keeping empty. Versailles 1919: use, as already prohibited; making, by Germany; keeping, what serves it, by Germany. "
            "Geneva 1925: use, in war; making and keeping empty. Paris 1993: all three, always.")
def forbids(c):
    page(c, FULL, 2.45)
    yes = lambda *w: (list(w), SOURCE)
    grid(c, (0.05, 3.55, 7.45, 10.45, 13.4), 6.15, (0.7, 1.08, 1.08, 1.08, 1.08, 1.08), [
        ["the text", "use", "making", "keeping"],
        ["The Hague, 1899", yes("in projectiles, among", "those who signed"), NO, NO],
        ["The Hague, 1907", yes("poison and", "poisoned weapons"), NO, NO],
        ["Versailles, 1919", yes("``prohibited''", "already"), yes("by Germany"), yes("what serves it,", "by Germany")],
        ["Geneva, 1925", yes("in war"), NO, NO],
        ["Paris, 1993", yes("always"), yes("always"), yes("always")],
    ], middle=(1, 2, 3))
