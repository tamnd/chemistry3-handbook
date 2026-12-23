"""E1, Chapter 13, fig:cla-six-fields. The back of an invented cosmetic with six numbers, and the question of each field."""

from _e1 import page
from _e1_13 import BACK_SIDE, WARN, note
from _e1_label import pack

from chb.figlib import FULL, figure

FIELDS = (("What is it?", 0), ("How much is it?", 1), ("What is in it?", 2), ("How is it used?", 4), ("What to be careful with?", 5),
          ("Who made it, and when?", 7))


@figure("e1-13-six-fields", size=(FULL, 2.6), kind="drawing",
        alt="The back of an invented shampoo with nine lines. Six numbers stand beside them, each with a question: what is it, how much is it, "
            "what is in it, how is it used, what to be careful with, who made it and when.")
def fields(c):
    page(c, FULL, 2.6)
    ends = pack(c, 0.3, 0.35, 6.6, 5.9, "Meadow", ("Shampoo for dry hair", "250 mL", "Ingredients: Aqua, Sodium", "Laureth Sulfate, Glycerin, ...",
                "Use: on wet hair, then rinse.", "Keep out of the eyes. If it gets in,", r"rinse at once. \quad 12 months", "Meadow Works, 2 Example Street",
                "Batch: L 2208"), BACK_SIDE, head="")
    for k, (question, line) in enumerate(FIELDS):
        y = ends[line][1][1]
        colour = WARN if k == 4 else BACK_SIDE
        c.segment((7.0, y), (7.75, y), color=colour, width=0.9)
        c.circle((8.0, y), 0.21, fill=colour, color=colour, width=0.5)
        c.text((8.0, y), str(k + 1), pos="center", color="white")
        note(c, 8.4, y, question)
