"""F4, Chapter 9, fig:grp-glucose. The open chain of glucose, with its aldehyde at carbon 1."""

from _f4_chain import numbers
from _f4_groups import KINDS, MARK, has, marked, page

from chb.figlib import FULL, figure, molecules

MOL = has(molecules.structure("structures/glucose-open.yaml"), "aldehyde", "alcohol", "alcohol", "alcohol", "alcohol", "alcohol")


@figure("f4-09-sugar-has-an-al", size=(FULL, 1.6), aspect="auto", kind="structure",
        alt="The skeleton of the open chain of glucose with the numbers 1 to 6 at its carbons. Carbon 1 is a C=O with an H "
            "and has a band for the aldehyde. Each of the other five carbons has an OH with a blue band.")
def sugar_has_an_al(c):
    page(c, FULL, 1.6)
    marked(c, MOL, (4.3, 2.1), bond=0.95, r=0.25)
    chain = [2, 3, 5, 7, 9, 11]
    assert all(MOL.atoms[n - 1].symbol == "C" for n in chain)
    c.text((9.0, 2.9), r"\strut one C=O at the end: \textbf{al}", color=KINDS["aldehyde"].colour, pos="right")
    c.text((9.0, 2.2), r"\strut five OH: five times \textbf{ol}", color=KINDS["alcohol"].colour, pos="right")
    c.text((9.0, 1.5), r"\strut the name: gluc\textbf{ose}", color="mutedtext", pos="right")
