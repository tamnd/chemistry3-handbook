"""B3, Chapter 10, fig:swi-helper-and-brake. The four cases of the operon."""

from _b3 import page
from _b3_01 import words
from _b3 import hook, cross
from _b3_10 import AID, BRAKE, WORKER, dna, gene, helper, place, polymerase, repressor
from chb.figlib import FULL, figure

CASES = ((True, False, "off"), (True, True, "a little"), (False, False, "off"), (False, True, "much"))


@figure("b3-10-helper-and-brake", size=(FULL, 3.6), aspect="auto", kind="table",
        alt="Four rows. With grape sugar and without milk sugar the repressor sits on the DNA: off. With both sugars only a polymerase sits there loosely: a little. Without both the helper and the repressor sit there: off. With milk sugar only, the helper and the polymerase sit there: much.")
def helper_brake(c):
    page(c, FULL, 3.6)
    for x, t in ((1.2, "grape sugar"), (3.3, "milk sugar"), (7.9, "at the start of the gene"), (12.5, "product")):
        words(c, x, 8.8, t, colour="mutedtext")
    c.segment((0.1, 8.5), (13.4, 8.5), color="ink", width=0.9)
    for j, (grape, milk, out) in enumerate(CASES):
        y = 7.0 - 2.05 * j
        for x, yes in ((1.2, grape), (3.3, milk)):
            (hook if yes else cross)(c, x, y + 0.35, 0.18 if yes else 0.14)
        dna(c, 4.7, y - 0.3, 3.9)
        place(c, 5.35, y - 0.3, 0.7, AID, 0.2)
        place(c, 6.65, y - 0.3, 1.2, WORKER, 0.2)
        place(c, 7.75, y - 0.3, 0.8, BRAKE, 0.2)
        gene(c, 8.45, y - 0.3, 2.6, "gene")
        if not grape:
            helper(c, 5.35, y - 0.15, 0.95)
        if milk:
            polymerase(c, 6.75, y - 0.15, 0.95)
        else:
            repressor(c, 7.75, y - 0.17, 0.72)
        words(c, 12.5, y + 0.35, out, colour=AID if out == "much" else "ink")
        c.segment((0.1, y - 0.75), (13.4, y - 0.75), color="#D5D9DE", width=0.6)
    for x, ink, t in ((0.4, AID, "helper"), (3.0, WORKER, "polymerase"), (6.4, BRAKE, "repressor")):
        c.circle((x, -0.0 + 0.12), 0.12, fill=ink, color=ink, width=0.5)
        words(c, x + 0.22, 0.12, t, "right")
