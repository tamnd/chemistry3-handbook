"""I2, Chapter 8, fig:mlo-which-model. Six questions, and which of the two models answers each."""

from _i2_08 import page
from chb.figlib import FULL, figure
from chb.figlib.table import Table

ROWS = (("How many levels, and which are equal?", "yes", "yes"), ("How many single electrons, if the gap is known?", "yes", "yes"), ("Why has ammonia a larger gap than fluoride?", "no", "yes"),
        ("How large is the gap, with no measurement?", "no", "roughly: compute"), ("Where are the electrons?", "all on the metal", "shared"), ("How strong is the bond?", "no", "not from the gap"))


@figure("i2-08-which-model-for-which-question", size=(FULL, 2.4), aspect="auto", kind="drawing",
        alt="A table with six questions and two models. How many levels: both. How many single electrons if the gap is known: both. Why ammonia has a larger gap than fluoride: only the ligand field. How large the gap is with no measurement: the "
            "crystal field no, the ligand field only roughly and by computation. Where the electrons are: all on the metal, or shared. How strong the bond is: neither, not from the gap.")
def which_model_for_which_question(c):
    page(c, FULL, 2.4)
    rows = [["question", "crystal field", "ligand field"], *ROWS]
    Table(c, [[r"\strut " + w for w in r] for r in rows], height=0.8, widths=[7.0, 2.8, 3.1], at=(0.25, 5.85), align=["left", "center", "center"])
