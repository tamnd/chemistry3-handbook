"""O1, Chapter 6, fig:mir-tree. The questions that sort two molecules with one formula."""

from _o1_06 import GREY, IN, ONE, OTHER, box, grey, link, page

from chb.figlib import FULL, figure


@figure("o1-06-summary-tree-of-isomers", size=(FULL, 3.15), aspect="auto", kind="drawing",
        alt="A tree with three questions about two different molecules with one formula. Are the same atoms joined? If no: constitutional isomers. Does a turn "
            "about single bonds make one from the other? If yes: two shapes of one substance. Is one the mirror image of the other? If yes: "
            "enantiomers. If no: diastereomers.")
def tree(c):
    page(c, FULL, 3.15)
    x, xr = 3.3, 10.2
    start = box(c, x, 7.45, 5.9, 0.75, "two molecules, one formula", GREY)
    q1 = box(c, x, 5.85, 5.9, 0.95, ["Are the atoms joined", "in the same order?"], ONE, True)
    q2 = box(c, x, 3.9, 5.9, 0.95, ["Does a turn about single bonds", "make one from the other?"], ONE, True)
    q3 = box(c, x, 1.95, 5.9, 0.95, ["Is one the mirror image", "of the other?"], ONE, True)
    a1 = box(c, xr, 5.85, 5.9, 0.95, ["constitutional isomers", "ethanol and methoxymethane"], GREY)
    a2 = box(c, xr, 3.9, 5.9, 0.95, ["two shapes of one substance", "two conformers of butane"], GREY)
    a3 = box(c, xr, 1.95, 5.9, 0.95, ["enantiomers", r"(\emph{R})- and (\emph{S})-2-bromobutane"], OTHER, True)
    a4 = box(c, x, 0.38, 5.9, 0.7, r"diastereomers", IN, True)
    link(c, start, q1)
    link(c, q1, q2, "yes", side=-1)
    link(c, q2, q3, "no", side=-1)
    link(c, q3, a4, "no", side=-1)
    link(c, q1, a1, "no")
    link(c, q2, a2, "yes")
    link(c, q3, a3, "yes")
    grey(c, 6.5, 0.38, r"\emph{meso} and (2\emph{R},3\emph{R}); \emph{cis} and \emph{trans}", pos="right")
