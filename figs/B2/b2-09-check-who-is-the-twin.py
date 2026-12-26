"""B2, Chapter 9: check who is the twin."""

from _b2_09 import NITROGEN, STRUT, amino, molecule, page, words
from chb.figlib import FULL, figure


@figure("b2-09-check-who-is-the-twin", size=(FULL, 2.75), aspect="auto", kind="structure",
        alt="In a frame the ion of valine, with a plus charge on its NH3 group. Beside it are four molecules with the letters A to "
            "D. A has an OH group at the place of the amino group. B has a double-bonded O there, but one carbon atom fewer at the "
            "end. C has a double-bonded O there and the side chain of valine. D has the double-bonded O at the end of the side "
            "chain.")
def check_who_is_the_twin(c):
    page(c, FULL, 2.75)
    c.rounded_rect(0.25, 1.35, 4.35, 5.6, 0.2, color=NITROGEN, width=1.4, fill="white")
    amino(c, (1.35, 3.3), "valine")
    words(c, 2.3, 1.75, "valine")
    for t, x, y in (("A", 5.0, 6.3), ("B", 9.4, 6.3), ("C", 5.0, 2.8), ("D", 9.4, 2.8)):
        c.text((x, y), STRUT + rf"\textbf{{{t}}}", gap=0)
    amino(c, (6.3, 4.65), "valine", top="OH", shine=False)
    amino(c, (10.7, 4.65), "", top="O", shine=False, side=("CC", [(2, 0), (3, 0.5)]))
    amino(c, (6.3, 1.15), "valine", top="O", shine=False)
    molecule(c, (10.7, 1.15), "C(=O)([O-])CC(C)C=O", [(0, 0), (-1, 0.5), (0, -1), (1, 0.5), (2, 0), (2, -1), (3, 0.5), (4, 0)])
