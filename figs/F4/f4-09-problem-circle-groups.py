"""F4, Chapter 9, fig:grp-problem-circle. Five molecules with their groups to mark."""

from _f4_five import five
from _f4_groups import page

from chb.figlib import FULL, figure



@figure("f4-09-problem-circle-groups", size=(FULL, 3.45), aspect="auto", kind="structure",
        alt="Five skeletons with the letters a to e. Capsaicin has a long chain with an amide, a double line and a ring with "
            "OH and OCH3. Aspartame has an acid, an NH2, an amide, an ester and a ring. Vanillin has a ring with CHO, OH and "
            "OCH3. Eugenol has a ring with OH, OCH3 and a short chain with a double line. Geranial has a chain with CHO and "
            "two double lines.")
def problem_circle_groups(c):
    page(c, FULL, 3.45)
    five(c, answer=False)
