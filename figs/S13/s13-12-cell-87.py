"""S13, Chapter 12, fig:dec-cell-87. The elements that were known in 1938, in the places of today, and the empty box 87."""

from chb.figlib import FULL, figure, ptable
from chb.figlib import elements

NEIGHBOURS = "Li", "Na", "K", "Rb", "Cs"
EMPTY = 61, 85, 87
KNOWN = [s for s in elements.SYMBOLS if elements.element(s).number <= 92 and elements.element(s).number not in EMPTY]
RED = "#BE123C"
assert len(KNOWN) == 89 and ptable.cell("Fr")[0] == ptable.cell("Cs")[0] and ptable.cell("Fr")[1] == ptable.cell("Cs")[1] - 1


@figure("s13-12-cell-87", size=(FULL, 2.9), kind="periodic-table",
        alt="The periodic table with the elements that were known in 1938. In the first column lithium, sodium, potassium, rubidium "
            "and caesium are coloured. Under caesium stands an empty box with a thick frame and the number 87. The boxes 61 and 85 "
            "are empty too.")
def table(c):
    ptable.ptable(c, colours={s: "#99F6E4" for s in NEIGHBOURS}, only=set(KNOWN))
    for z in EMPTY:
        x, y = ptable.cell(elements.SYMBOLS[z - 1])
        big = z == 87
        c.path([(x - 0.5, y - 0.5), (x + 0.5, y - 0.5), (x + 0.5, y + 0.5), (x - 0.5, y + 0.5)], closed=True, color=RED if big else "muted", width=1.8 if big else 0.7, dash="solid" if big else "dashed", fill="white")
        c.label((x, y), str(z), pos="center", color=RED if big else "mutedtext", size="footnotesize", tick=True)
    x, y = ptable.cell("Fr")
    c.arrow((x - 1.4, y - 1.6), (x - 0.45, y - 0.6), color=RED, width=1.2)
    c.text((x - 0.6, y - 1.95), "which element?", color=RED, size="footnotesize")
