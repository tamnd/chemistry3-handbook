"""F6, Chapter 8, fig:smo-two-men. Two roads to the same result in the autumn of 1874."""

from _f6_08 import FULL, INK, SOURCE, TETRA, ALL, arrow, canvas, card, figure, say, solid


@figure("f6-08-two-young-men", size=(FULL, 2.35), aspect="auto", kind="drawing",
        alt="Two rows of cards that lead to one tetrahedron at the right. Above: Kekulé, carbon has four bonds; van 't Hoff counts bottles, Utrecht, 5 September 1874. Below: Pasteur, light and symmetry; Le Bel asks when symmetry is lost, Paris, November 1874.")
def roads(c):
    canvas(c, FULL, 2.35)
    rows = ((4.45, ["Kekul\\'e:", "carbon has", "four bonds"], ["van 't Hoff asks: where are", "the four? He counts bottles.", "Utrecht, 5 September 1874"]),
            (1.5, ["Pasteur:", "light and", "symmetry"], ["Le Bel asks: when does a", "thing lose its symmetry?", "Paris, November 1874"]))
    for y, a, b in rows:
        card(c, 0.05, y - 1.0, 2.9, y + 1.0, INK, 0.97)
        say(c, 1.47, y + 0.42, a)
        arrow(c, (3.0, y), (3.85, y), INK)
        card(c, 3.95, y - 1.0, 9.2, y + 1.0, SOURCE, 0.95)
        say(c, 6.57, y + 0.42, b)
    arrow(c, (9.35, 4.2), (10.3, 3.65), SOURCE)
    arrow(c, (9.35, 1.75), (10.3, 2.3), SOURCE)
    solid(c, 11.75, 2.75, 1.25, TETRA, ("", "", "", ""), turn=20, tilt=16, r=0.2, edges=ALL)
