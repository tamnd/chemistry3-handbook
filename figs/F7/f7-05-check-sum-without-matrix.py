"""F7, Chapter 5, fig:mtx-bf3. Boron trifluoride with four of its moves."""

from _f7 import MIRROR, TURN, around, page
from _f7_05 import mark, polar, square, tint

from chb.figlib import FULL, elements, figure


@figure("f7-05-check-sum-without-matrix", size=(FULL, 1.85), kind="drawing",
        alt="Boron trifluoride from above four times, a flat star with one fluorine atom at the top. First a bent blue arrow for the turn C 3. Then a blue axis C 2 in the plane of the page, through the boron atom and the upper fluorine atom. Then an orange broken frame round the whole molecule for the mirror sigma h in the plane of the page. Last an orange broken line through the boron atom and the upper fluorine atom for the mirror sigma v, which stands upright on the page.")
def fluoride(c):
    page(c, FULL, 1.85)
    for k, (word, color) in enumerate((("C_3", TURN), ("C_2", TURN), (r"\sigma_{\mathrm{h}}", MIRROR), (r"\sigma_{\mathrm{v}}", MIRROR))):
        at = (1.75 + 3.33 * k, 2.0)
        if k == 2:
            square(c, (at[0] - 1.35, 0.75), (at[0] + 1.35, 3.5), color=MIRROR, fill=tint(MIRROR, 0.9), width=1.2, dash="dashed")
        if k in (1, 3):
            c.segment((at[0], 0.75), (at[0], 3.55), color=color, width=1.4, dash="dashed" if k == 3 else "solid")
        if k == 1:
            mark(c, (at[0], 3.7), 2)
        for a in (90, 210, 330):
            c.segment(at, polar(1.0, a, at), width=1.3)
        for a in (90, 210, 330):
            elements.atom(c, polar(1.0, a, at), "F", 0.26)
        elements.atom(c, at, "B", 0.28)
        if k == 0:
            around(c, at, 1.42, 98, 104, TURN)
        c.label((at[0] - (0 if k != 1 else 0), 4.3), word, pos="center", color=color)
