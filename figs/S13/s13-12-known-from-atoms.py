"""S13, Chapter 12, fig:dec-known-from-atoms. The elements that nobody has seen as a piece."""

from chb.figlib import FULL, elements, figure, ptable

ATOMS = {s: "#FDE68A" for s in elements.SYMBOLS if elements.element(s).number in (85, 87) or elements.element(s).number >= 100}
assert len(ATOMS) == 21


@figure("s13-12-known-from-atoms", size=(FULL, 3.0), kind="periodic-table",
        alt="The periodic table of 118 elements. Coloured are astatine, francium and all 19 elements from fermium, number 100, to "
            "oganesson, number 118. Nobody has seen a piece of them.")
def table(c):
    ptable.ptable(c, colours=ATOMS)
    c.path([(3.6, -0.75), (4.3, -0.75), (4.3, -1.35), (3.6, -1.35)], closed=True, color="muted", width=0.7, fill="#FDE68A")
    c.text((4.5, -1.05), "known from atoms only", pos="right", size="footnotesize")
