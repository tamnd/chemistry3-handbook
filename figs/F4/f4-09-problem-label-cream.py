"""F4, Chapter 9, fig:grp-problem-cream. A tube of hand cream with systematic names in its list."""

import numpy as np
from _f4_groups import MARK, page
from _f4_tags import STRUT, tint

from chb.figlib import FULL, figure



@figure("f4-09-problem-label-cream", size=(FULL, 2.1), aspect="auto", kind="drawing",
        alt="A tube of hand cream that lies on its side. At the left its cap, at the right its flat end. On the tube stands: "
            "Hand cream. Ingredients: water, propane-1,2-diol, hexadecan-1-ol, octyl ethanoate, methyl 4-hydroxybenzoate.")
def problem_label_cream(c):
    page(c, FULL, 2.1)
    c.rounded_rect(0.35, 1.3, 1.7, 4.0, 0.12, color=MARK, width=1.0, fill=tint(MARK, 0.55))
    for y in np.linspace(1.6, 3.7, 8):
        c.segment((0.5, y), (1.55, y), color=MARK, width=0.6)
    c.path([(1.7, 1.55), (2.3, 0.75), (12.4, 0.35), (12.4, 4.95), (2.3, 4.55), (1.7, 3.75)], color=MARK, width=1.0, closed=True, fill=tint(MARK, 0.88))
    c.path([(12.4, 0.3), (13.05, 0.3), (13.05, 5.0), (12.4, 5.0)], color=MARK, width=1.0, closed=True, fill=tint(MARK, 0.7))
    c.text((7.2, 4.05), STRUT + r"\textbf{HAND CREAM}", color=MARK)
    c.rounded_rect(2.75, 0.95, 11.9, 3.6, 0.1, color="muted", width=0.8, fill="white")
    c.text((3.0, 3.2), STRUT + "Ingredients", pos="right", gap=0, size="footnotesize", color="mutedtext")
    for k, line in enumerate(("water, propane-1,2-diol, hexadecan-1-ol,", "octyl ethanoate, methyl 4-hydroxybenzoate")):
        c.text((3.0, 2.5 - 0.75 * k), STRUT + line, pos="right", gap=0)
