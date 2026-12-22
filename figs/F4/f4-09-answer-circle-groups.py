"""F4, Chapter 9, fig:grp-answer-circle. The groups of the five molecules, marked."""

from _f4_five import five
from _f4_groups import page

from chb.figlib import FULL, figure



@figure("f4-09-answer-circle-groups", size=(FULL, 3.45), aspect="auto", kind="structure",
        alt="The five skeletons again with a coloured band under each group and the words below. Capsaicin: amide, OH, ether, "
            "double bond. Aspartame: acid, ester, amide, amine. Vanillin: aldehyde, OH, ether. Eugenol: OH, ether, double "
            "bond. Geranial: aldehyde and two double bonds.")
def answer_circle_groups(c):
    page(c, FULL, 3.45)
    five(c, answer=True)
