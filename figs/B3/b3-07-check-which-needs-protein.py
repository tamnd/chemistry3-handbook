"""B3, Chapter 7, fig:rnp-check-protein. RNA 1 uses a loose G, RNA 2 needs protein, RNA 3 has its own A. The last glass had no magnesium ions; the figure does not say it."""

from _b3 import note, page, table
from chb.figlib import FULL, figure

ROWS = [["", "with everything", "without protein", "without loose G", "without ?"],
        ["RNA 1", "+", "+", "-", "-"], ["RNA 2", "+", "-", "+", "-"], ["RNA 3", "+", "+", "+", "-"]]


@figure("b3-07-check-which-needs-protein", size=(FULL, 1.75), aspect="auto", kind="drawing",
        alt="A table with three RNAs and four glasses. With everything all three introns come out. Without protein those of RNA 1 and RNA 3 come out. Without the loose letter G those of RNA 2 and RNA 3 come out. In the last glass, without something that is not named, none comes out.")
def check_which_needs_protein(c):
    page(c, FULL, 1.75)
    table(c, 0.3, 4.2, [1.9, 2.8, 2.8, 2.8, 2.5], ROWS, 0.75)
    c.text((0.35, 0.65), "a hook: the intron comes out", pos="right", color="mutedtext", gap=0)
    note(c, 13.2, 0.65)
