"""Q2, Chapter 2, fig:lev-loop. One round: matrix, orbitals, cloud, new matrix, and the two tables that never change."""
from _q2_02 import FORCE, FULL, HF, HYBRID, INK, STRUT, box, card, figure, lines, page


@figure("q2-02-rounds-in-a-loop", size=(FULL, 2.9), kind="drawing",
        alt="On the left two cards that never change: a table with overlap, motion and pull for 28 pairs, and a table with 406 pushes. On the right a circle of three boxes: matrix, orbitals, cloud. "
            "Arrows lead from the matrix to the orbitals, from the five lowest orbitals to the cloud, and from the cloud with the tables back to the matrix. A box at the bottom asks: is the energy the same as before? "
            "Yes means the end.")
def loop(c):
    page(c, FULL, 2.9)
    c.text((1.75, 7.0), STRUT + "made once", color="muted")
    card(c, 0.15, 4.75, 3.35, 6.6, color=FORCE, width=1.1)
    lines(c, 1.75, 6.1, "28 pairs:", "overlap, motion,", "pull of the nuclei")
    card(c, 0.15, 2.65, 3.35, 4.1, color=FORCE, width=1.1)
    lines(c, 1.75, 3.6, "406 pushes", r"$(ab\vert cd)$", step=0.5)
    c.text((8.75, 7.0), STRUT + "made again in each round", color="muted")
    box(c, 5.2, 4.9, 7.5, 6.2, "matrix", color=HF)
    box(c, 10.3, 4.9, 12.9, 6.2, "seven orbitals", color=HYBRID)
    box(c, 7.75, 2.5, 10.35, 3.7, "cloud of ten", "electrons", color=INK)
    c.arrow((7.65, 5.55), (10.15, 5.55), color=INK, width=1.5)
    c.text((8.9, 5.85), STRUT + "solve")
    c.arrow((11.6, 4.75), (10.5, 3.45), color=INK, width=1.5)
    lines(c, 11.45, 3.85, "fill the", "five lowest", pos="right")
    c.arrow((7.6, 3.45), (6.35, 4.75), color=INK, width=1.5)
    c.text((7.15, 4.4), STRUT + "add up", pos="right", gap=0)
    c.arrow((3.5, 5.55), (5.05, 5.55), color=FORCE, width=1.3)
    c.arrow((3.5, 3.4), (5.6, 4.75), color=FORCE, width=1.3)
    c.arrow((9.05, 2.35), (9.05, 1.5), color=INK, width=1.5)
    card(c, 5.2, 0.35, 12.9, 1.35, color="muted")
    c.text((9.05, 0.85), STRUT + "Energy as in the round before? Then stop.")
