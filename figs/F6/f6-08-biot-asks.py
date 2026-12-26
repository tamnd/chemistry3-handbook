"""F6, Chapter 8, fig:smo-biot. The six steps of the control of Biot, and whose hands did each of them."""

from _f6_08 import FULL, INK, SLIP, SOURCE, arrow, canvas, card, figure, mid

STEPS = (("B", ["gives his own acid,", "which he has tested"]), ("B", ["gives the bases", "for the salt"]), ("P", ["makes the salt", "before Biot's eyes"]),
         ("P", ["sorts, and says it:", "these right, those left"]), ("B", ["weighs and", "dissolves"]), ("B", ["measures, the", "left heap first"]))
WHO = {"B": ("Biot", SOURCE), "P": ("Pasteur", SLIP)}


@figure("f6-08-biot-asks", size=(FULL, 2.2), aspect="auto", kind="drawing",
        alt="Six numbered boxes in two rows. 1, Biot gives his own acid, which he has tested. 2, Biot gives the bases for the salt. 3, Pasteur makes the salt before Biot's eyes. 4, Pasteur sorts, and says it: these right, those left. 5, Biot weighs and dissolves. 6, Biot measures, the left heap first.")
def steps(c):
    canvas(c, FULL, 2.2)
    for k, (who, words) in enumerate(STEPS):
        x, y = 0.1 + 4.5 * (k % 3), 3.05 if k < 3 else 0.2
        name, colour = WHO[who]
        card(c, x, y, x + 4.1, y + 2.3, colour, 0.95)
        c.circle((x + 0.4, y + 1.9), 0.24, color=colour, fill="white", width=1.1)
        mid(c, x + 0.4, y + 1.9, str(k + 1), color=colour)
        mid(c, x + 2.2, y + 1.45, words, color=INK)
        c.segment((x + 0.2, y + 0.75), (x + 3.9, y + 0.75), color=colour, width=0.6)
        mid(c, x + 2.05, y + 0.38, rf"hands: \textbf{{{name}}}", color=colour)
        if k % 3 < 2:
            arrow(c, (x + 4.13, y + 1.45), (x + 4.47, y + 1.45), INK)
