"""B2, Chapter 7, fig:cit-synthase. Citrate synthase open and closed, one ball for each residue."""

import numpy as np
from _b2_07 import FULL, LABEL, SULFUR, figure, page, say, tint
from _b2_07_space import SMALL, shape

H = 3.0
LARGE, PART = "#1E3A5F", "#2AA198"


@figure("b2-07-synthase-closes", size=(FULL, H), kind="molecule-3d",
        alt="Two clouds of balls side by side, one ball for each of 437 amino acids. A part of about one hundred balls is in another colour. Left, open: this part stands away from the rest, and the red citrate lies in an open gap. Right, closed: the part has turned towards the rest, the gap is shut, and coenzyme A lies beside the citrate.")
def draw(c):
    page(c, FULL, H)
    s = 0.094
    for which, x, t in (("open", 3.3, "open, 1CTS"), ("closed", 10.1, "closed, 2CTS")):
        balls, citrate, coa = shape(which)
        items = [(p[2], p, PART if k + 1 in SMALL else LARGE) for k, p in enumerate(balls)]
        for z, p, ink in sorted(items, key=lambda i: i[0]):
            c.circle((x + s * p[0], 3.95 + s * p[1]), 0.15, n=16, fill=tint(ink, max(0.0, min(0.75, 0.4 - z / 60))), color="white", width=0.35)
        for p in coa:
            c.circle((x + s * p[0], 3.95 + s * p[1]), 0.1, n=16, fill="#F59E0B", color=SULFUR, width=0.4)
        for p in citrate:
            c.circle((x + s * p[0], 3.95 + s * p[1]), 0.1, n=16, fill="#DC2626", color=LABEL, width=0.4)
        say(c, x, 7.3, t)
    for x, ink, t in ((0.5, LARGE, "large part"), (3.3, PART, "small part, 276 to 378"), (8.0, "#DC2626", "citrate"), (10.3, "#F59E0B", "coenzyme A")):
        c.circle((x, 0.35), 0.13, fill=ink, color=ink)
        say(c, x + 0.25, 0.35, t, "right")
    assert np.isfinite(s)
