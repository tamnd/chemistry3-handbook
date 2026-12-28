"""Q2, Chapter 1, fig:pln-alanine-plan. The form filled in for alanine."""
from _q2_01 import FULL, PARTS, figure, form, page

ENTRIES = (("Which shape in the gas? How far down does water pull", "the shape with two charges?"), ("shape against shape; then neutral against two charges,", "in the gas and in water: all C$_3$H$_7$NO$_2$, 48 electrons"),
           ("gas at 0 K with all shapes that a search finds;", "then water as a smooth medium"), ("B3LYP-D4, set of medium size, for the shapes;", "one better method for the last energies"),
           ("1 to 2 kJ/mol needed: less than most methods promise!",), ("measured constants of turning of two shapes",), ("two good methods disagree: no winner is named",))


@figure("q2-01-plan-for-alanine", size=(FULL, 3.4), kind="drawing",
        alt="The form of seven parts for alanine. Question: which shape in the gas, and how far does water pull down the shape with two charges. Difference: shape against shape, then neutral against two charges, all with 48 electrons. "
            "Model: gas at 0 kelvin, then water as a smooth medium. Method: B3LYP-D4, then one better method. The row allowed error is orange: 1 to 2 kilojoules per mole are needed. Test: measured constants of turning. End: if two good methods disagree, no winner is named.")
def alanine(c):
    page(c, FULL, 3.4)
    form(c, 0.2, 0.2, 13.25, 8.4, list(zip(PARTS, ENTRIES, strict=True)), name=2.6, mark={4})
