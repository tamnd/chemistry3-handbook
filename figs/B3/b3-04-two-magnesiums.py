"""B3, Chapter 4, fig:rpl-two-magnesiums. The step that adds a letter, with two arrows for the bonds and one for the hydrogen ion, and the two magnesium ions: the first one between the 3' oxygen and the first phosphate, the second one at all three phosphates (Batra 2006)."""

from _b3 import page
from _b3_01 import words
from _b3_04 import HOLD, adding
from _b3_strand import end
from chb.figlib import FULL, figure


@figure("b3-04-two-magnesiums", size=(FULL, 2.6), aspect="auto", kind="mechanism",
        alt="In one line stand the oxygen at the end of the strand, the first phosphorus of the new letter and the oxygen that leaves with the two other phosphates. A curved arrow goes from a free pair of the first oxygen to phosphorus, another one from the bond that breaks to the oxygen that leaves. Two magnesium ions stand above, and below a base takes a hydrogen ion.")
def two_magnesiums(c):
    page(c, FULL, 2.6)
    x, y = 3.0, 3.05
    adding(c, x, y)
    end(c, x - 0.12, y - 0.32, "3", "left")
    words(c, x + 1.15, y + 2.3, "first ion", colour="#4D7C0F")
    words(c, x + 4.0, y + 2.9, "second ion", colour="#4D7C0F")
    words(c, x + 5.2, y + 2.9, "side chains of the enzyme hold both", "right", HOLD)
    words(c, x + 6.9, y - 1.5, "leave as diphosphate", colour="mutedtext")
