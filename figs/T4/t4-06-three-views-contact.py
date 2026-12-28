"""T4, Chapter 6, opening. The contact process in three views."""

from _t4_06 import ENERGY, FULL, GREY, MASS, MELT, arrow, figure, page, panel, pt, tint, tower, words

H = 2.85


@figure("t4-06-three-views-contact", size=(FULL, H), kind="three-views",
        alt="Three views of the contact process. What you see: a tower with four layers of grains, the gas goes in at the top and out below. What the molecules do: sulfur dioxide and oxygen go into a thin film of melt on a grain, and sulfur trioxide leaves it. What the symbols say: two sulfur dioxide and one oxygen give two sulfur trioxide, with arrows both ways, and 198 kilojoules are set free.")
def way(c):
    page(c, FULL, H)
    panel(c, 0.1, 0.1, 4.4, 7.1, "What you see")
    tower(c, 1.2, 1.55, 3.3, 5.6, (0.25, 0.35, 0.5, 0.65), r=0.1)
    arrow(c, [(2.25, 6.3), (2.25, 5.65)])
    arrow(c, [(2.25, 1.5), (2.25, 0.95)])
    words(c, 2.25, 0.45, "Four beds in a tower.")

    panel(c, 4.55, 0.1, 8.95, 7.1, "What the molecules do")
    c.path([(4.75, 1.3), (8.75, 1.3), (8.75, 2.55), (4.75, 2.55)], closed=True, color=None, width=0, fill=tint(GREY, 0.45))
    c.path([(4.75, 2.55), (8.75, 2.55), (8.75, 3.1), (4.75, 3.1)], closed=True, color=MELT, width=1.0, fill=tint(MELT, 0.55))
    words(c, 6.75, 2.82, "film of melt")
    words(c, 6.75, 1.9, "wall of the grain")
    pt.molecule(c, (5.35, 5.9), "SO2", r=0.24, turn=10)
    pt.molecule(c, (6.3, 5.2), "SO2", r=0.24, turn=-30)
    pt.molecule(c, (5.35, 4.7), "O2", r=0.24, turn=40)
    c.arrow((5.7, 4.2), (6.0, 3.3), width=1.2)
    c.arrow((7.3, 3.3), (7.6, 4.2), width=1.2)
    pt.molecule(c, (7.5, 4.9), "SO3", r=0.24, turn=15)
    pt.molecule(c, (8.1, 5.85), "SO3", r=0.24, turn=50)
    words(c, 6.75, 0.45, "They meet in the melt.")

    panel(c, 9.1, 0.1, 13.35, 7.1, "What the symbols say")
    words(c, 11.2, 4.75, r"$2\,\mathrm{SO_2} + \mathrm{O_2} \rightleftharpoons 2\,\mathrm{SO_3}$")
    words(c, 11.2, 3.3, ["198 kJ are set free"], colour=ENERGY)
    words(c, 11.2, 0.45, "The step can run back.")
