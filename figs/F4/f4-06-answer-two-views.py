"""F4, Chapter 6, fig:dep-answer-two-views. One propane-1,2-diol with wedges and as seen along its two carbon bonds."""

import numpy as np
from _f4_06 import bond, clear, group, page, spokes

from chb.figlib import FULL, figure

R = 0.45


@figure("f4-06-answer-two-views", size=(FULL, 1.8), aspect="auto", kind="structure",
        alt="Propane-1,2-diol, C3H8O2. The skeleton with OH at carbon 1 in the page and OH at carbon 2 on a full wedge. Along the "
            "bond from carbon 1 to 2: front OH at twelve o'clock, back OH at two and CH3 at six. Along the bond from carbon 2 "
            "to 3: front carbon 1 at six, OH at two and H at ten; back three H at twelve, four and eight.")
def answer_two_views(c):
    page(c, FULL, 1.8, low=0.0)
    p = [np.array(v) for v in ((0.95, 3.1), (1.75, 2.45), (2.75, 3.1), (3.65, 2.45))]
    box = group(c, p[0], "OH", "left")
    c.segment(p[0] + clear(p[0], p[1], box) * (p[1] - p[0]) / np.linalg.norm(p[1] - p[0]), p[1], width=1.0)
    c.path(p[1:], width=1.0)
    q = p[2] + (0, 0.95)
    bond(c, p[2], q - (0, clear(q, p[2], group(c, q, "OH"))), "w")
    for k, d in ((1, (0, -0.3)), (2, (0, -0.32)), (3, (0, -0.3))):
        c.text(p[k] + d, str(k), color="mutedtext")
    for x, front, back, words in ((7.0, ("OH", "H", "H"), (("CH3", "H", "OH"), 180), "from 1 to 2"),
                                  (11.2, ("CH2OH", "H", "OH"), (("H", "H", "H"), 0), "from 2 to 3")):
        o = (x, 2.75)
        spokes(c, o, back[0], back[1], 1.0, inner=R)
        c.circle(o, R, width=1.0)
        spokes(c, o, front, 0 if front[0] == "OH" else 180, 1.0)
        c.text((x, 0.4), words, color="mutedtext")
    c.text((2.3, 0.4), "with wedges", color="mutedtext")
