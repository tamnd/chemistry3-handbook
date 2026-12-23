"""O1, Chapter 10, fig:alk-answer-ring. The five products of 1-methylcyclohexene."""

from _o1_10 import GREY, mid, mol, page, words

from chb.figlib import FULL, figure

H = 3.3
FIVE = [("1-bromo-1-methylcyclohexane", r"$\mathrm{HBr}$", "no hand"), ("1-methylcyclohexan-1-ol", r"$\mathrm{H_2O}$, acid", "no hand"),
        ("1-2-dibromo-1-methylcyclohexane-trans", r"$\mathrm{Br_2}$", r"\textit{trans}, a pair"),
        ("2-methylcyclohexan-1-ol-1r2r", r"$\mathrm{BH_3}$, then $\mathrm{H_2O_2}$", r"\textit{trans}, a pair"),
        ("1-methylcyclohexane-1-2-diol-cis", r"$\mathrm{MnO_4^{-}}$", r"\textit{cis}, a pair")]
X = (2.3, 6.73, 11.16)


@figure("o1-10-answer-ring-products", size=(FULL, H), kind="structure",
        alt="Five products in two rows. HBr: 1-bromo-1-methylcyclohexane, no hand. Water with acid: 1-methylcyclohexan-1-ol, no hand. Bromine: 1,2-dibromo-1-methylcyclohexane, trans. "
            "Borane, then peroxide: 2-methylcyclohexan-1-ol, trans. Permanganate: 1-methylcyclohexane-1,2-diol, cis.")
def answer(c):
    page(c, FULL, H)
    assert all(mol(r).counts["C"] == 7 for r, *_ in FIVE)
    for k, (record, partner, hand) in enumerate(FIVE):
        x, y = (X[k], 6.55) if k < 3 else ((4.5, 8.96)[k - 3], 2.3)
        words(c, x, y + 1.5, partner)
        mid(c, record, x, y, bond=0.72)
        words(c, x, y - 1.45, hand, GREY)
