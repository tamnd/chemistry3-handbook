"""P2, Chapter 1, fig:eqp-equation-gaps. A sign post with one equation and three empty boards."""

from _p2_01 import CO2, MARK, OXYGEN, SODA

from chb.figlib import BACK, FILL, FULL, figure, tint
from chb.figlib import chem as ch

ch.conserved({"NaHCO3": 3, "C6H8O7": 1}, {"CO2": 3, "H2O": 3, "Na3C6H5O7": 1})
ALT = ("A sign post. The board on top holds the balanced equation of the glass. Three empty boards under it point to "
       "the right. Beside them stand the questions: How fast? Chapter 6. How far? Chapters 4 and 5. Which way? "
       "Chapter 7.")


@figure("p2-01-equation-gaps", size=(FULL, 2.9), alt=ALT, kind="drawing")
def equation_gaps(c):
    c.path([(3.35, 0), (3.65, 0), (3.65, 6.35), (3.35, 6.35)], closed=True, width=0.9, fill=tint(SODA, 0.6), layer=BACK)
    c.segment((0, 0), (13.4, 0), color="muted", width=0.9, layer=BACK)
    c.rounded_rect(0.2, 5.0, 10.4, 6.0, 0.1, width=1.1, color=MARK, fill="white", layer=FILL)
    c.label((5.3, 5.5), r"\mathrm{3\,NaHCO_3 + C_6H_8O_7 \rightarrow 3\,CO_2 + 3\,H_2O + Na_3C_6H_5O_7}", pos="center")
    for k, (words, where, colour) in enumerate((("How fast?", "Chapter 6", OXYGEN), ("How far?", "Chapters 4 and 5", CO2),
                                                ("Which way?", "Chapter 7", SODA))):
        y = 3.5 - 1.35 * k
        c.path([(1.2, y), (5.9, y), (6.5, y + 0.48), (5.9, y + 0.96), (1.2, y + 0.96)], closed=True, width=1.0,
               color=colour, fill="white", layer=FILL)
        c.text((7.0, y + 0.48), words, pos="right", color=colour, gap=0)
        c.text((9.4, y + 0.48), where, pos="right", gap=0)
