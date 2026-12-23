"""E1, Chapter 9, fig:scl-clean-disinfect. Three words that are not the same."""

from _e1 import page

from chb.figlib import FULL, figure
from chb.figlib.table import Table

ROWS = [["clean", "takes dirt away", "a detergent and water", "each time"],
        ["sanitize", "kills bacteria", "a product that says so", "after cleaning and rinsing"],
        ["disinfect", "kills bacteria and viruses", "a product that says so", "after cleaning and rinsing"]]


@figure("e1-09-clean-then-disinfect", size=(FULL, 1.05), kind="graph",
        alt="A table with three words. To clean takes dirt away with a detergent and water. To sanitize kills bacteria. To disinfect kills bacteria and "
            "viruses. The last two come after cleaning and rinsing, with a product that says so.")
def words(c):
    page(c, FULL, 1.05)
    Table(c, ROWS, head=["word", "what it does", "with what", "when"], widths=(1.6, 4.0, 3.5, 4.2), height=0.6, at=(0.03, 2.55), align="left", pad=0.12)
