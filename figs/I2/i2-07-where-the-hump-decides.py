"""I2, Chapter 7, fig:hmp-decides. Five questions, and how much the crystal field has to say in each."""

from _i2_07 import RIGHT, WRONG, page, table
from chb.figlib import FULL, figure


@figure("i2-07-where-the-hump-decides", size=(FULL, 2.8), aspect="auto", kind="drawing",
        alt="A table: the colour comes from the gap, the whole of it. That the complex holds: almost nothing. Which of two neighbours in the row gives out more heat: often. Which hole an ion takes in a crystal: one voice among several. How "
            "long one ligand stays: often, see Chapter 12.")
def where_the_hump_decides(c):
    page(c, FULL, 2.8)
    rows = (("what colour the complex has", ("all of it", RIGHT), "Chapter 5"), ("which of two neighbours gives more heat", ("often decides", RIGHT), "nickel before zinc"),
            ("which hole an ion takes in a crystal", ("one voice of several", "#B45309"), "next section"), ("how long one ligand stays", ("often decides", RIGHT), "Chapter 12"),
            ("that the complex holds at all", ("almost nothing", WRONG), "manganese has zero"))
    table(c, (0.2, 8.6, 11.9), 6.7, ("the question", "what the shelves say to it", "see"), rows, step=1.08, bold=(1,))
