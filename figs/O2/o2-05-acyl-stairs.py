"""O2, Chapter 5, fig:acy-stairs. Two steps of the ladder and the middle between them, the still picture of interactive/acyl-stairs."""
# left out on purpose: every reagent and every named substance. The figure has classes and a direction only

from _o2_05 import CROSS, IN, OUT, general, page, panel, ring, short, way, words

from chb.figlib import FULL, figure

H = 2.75


@figure("o2-05-acyl-stairs", size=(FULL, H), aspect="auto", kind="structure",
        alt="Three fields. Left, the start: a thioester, R-CO-SR. Middle: a carbon atom with four single bonds, to R, to O minus, to SR with the number 10.6 and to OR with the "
            "number 16. A ring marks SR, the group with the lower number. Right, the end: an ester, R-CO-OR. Below stands: down the ladder.")
def stairs(c):
    page(c, FULL, H)
    for x0, x1, t in ((0.05, 3.55, "the start: a thioester"), (4.75, 8.75, "the middle"), (9.95, 13.41, "the end: an ester")):
        panel(c, x0, 1.2, x1, 6.0, "accent" if x0 == 4.75 else "muted", 0.95)
        words(c, max((x0 + x1) / 2, 1.9), 6.4, t)
    short(c, "thioester", 0.65, 3.75, OUT)
    short(c, "ester", 10.55, 3.75, IN)
    d, at = general(c, "[CH3:1][C:2]([O-:3])([CH3:6])[CH3:4]", CROSS, 6.55, 3.75, {1: "R", 4: "SR", 6: "OR"}, {4: OUT, 6: IN}, anchor=2, bond=0.95)
    ring(c, (at(4)[0] + 0.13, at(4)[1]), "accent", 0.4, 1.3)
    words(c, at(4)[0] + 0.13, at(4)[1] + 0.66, "10.6", OUT)
    words(c, at(6)[0] + 0.5, at(6)[1] - 0.05, "16", IN, "right")
    way(c, 3.7, 3.75, 0.9, IN, "OR in")
    way(c, 8.9, 3.75, 0.9, OUT, "SR out")
    words(c, 6.75, 0.75, "down the ladder: the lower number leaves, and the ester stays", "accent")
    words(c, 6.75, 0.25, r"the number is the p$K_\mathrm{a}$ of the acid of the group", "muted")
