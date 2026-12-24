"""O2, Chapter 2, fig:add-check-coat. Four plans on paper. The group that shall change has a band behind it."""

from _o2_02 import FULL, card, figure, page, ring, sign, sk, tag

H = 3.6
PLANS = (("A", "methyl-4-oxocyclohexane-1-carboxylate", (8, 9, 10, 11), "4-hydroxymethyl-cyclohexan-1-one", "strong hydride"),
         ("B", "methyl-4-oxocyclohexane-1-carboxylate", (1, 2), "methyl-4-hydroxycyclohexane-1-carboxylate", "mild hydride"),
         ("C", "methyl-cyclohexanecarboxylate", (7, 8, 9, 10), "cyclohexylmethanol", "strong hydride"),
         ("D", "4-methoxycyclohexan-1-one", (1, 2), "4-methoxycyclohexan-1-ol", "strong hydride"))


@figure("o2-02-check-needs-a-coat", size=(FULL, H), aspect="auto", kind="structure",
        alt="Four plans. A: a ring with a ketone and an ester, the ester shall become a CH2OH group, with a strong hydride. B: the same ring, the ketone shall become an OH group, with a mild "
            "hydride. C: a ring with an ester only, which shall become a CH2OH group, with a strong hydride. D: a ring with a ketone and an OCH3 group, the ketone shall become an OH "
            "group, with a strong hydride.")
def needs(c):
    page(c, FULL, H)
    for k, (letter, start, group, aim, tool) in enumerate(PLANS):
        y = 7.95 - 2.27 * k
        card(c, 0.05, y - 1.08, 13.4, y + 1.08)
        tag(c, 0.45, y + 0.7, letter)
        sk(c, start, 3.6, y, bond=0.6, highlight=group)
        sign(c, 7.15, y, "->", 1.9, tool)
        sk(c, aim, 10.6, y, bond=0.6)
