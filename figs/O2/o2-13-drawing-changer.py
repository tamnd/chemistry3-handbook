"""O2, Chapter 13, fig:sug-drawing-changer. On the way between two drawings of β-glucose. interactive/drawing-changer goes through all steps."""

import numpy as np
from _o2_13 import BONDS, CENTRE, between, disc, group, number, page, panel, say, stop

from chb.figlib import FULL, figure

H = 2.2
WORDS = {"O": "O", "a": "OH", "b": "OH", "c": "OH", "d": "OH", 6: "CH2OH"}


@figure("o2-13-drawing-changer", size=(FULL, H), aspect="auto", kind="structure",
        alt="Three fields, each on the way between two drawings of glucose, with the numbers 1 to 6 at the carbon atoms and a green disc on carbon 1. First the ladder lies on its side and its two ends come together, with a dotted line where the new bond will be. Then the flat ring bends to the chair. Last the chair spreads out to the skeleton.")
def changer(c):
    page(c, FULL, H)
    for x, t, words in ((2.27, 0.65, "from ladder to flat ring"), (6.73, 1.85, "from flat ring to chair"), (11.19, 2.5, "from chair to skeleton")):
        panel(c, x - 2.2, 0.62, x + 2.2, 5.45)
        say(c, x, 0.28, words)
        places, near = between(t)
        shift = np.mean([(min(q[k] for q in places.values()), max(q[k] for q in places.values())) for k in (0, 1)], axis=1)
        at = {k: 0.98 * (q - shift) + (x, 2.95) for k, q in places.items()}
        disc(c, at[1], CENTRE)
        c.segment(at[1], stop(at[1], at["O"] + (0.3 if t < 1 else 0, 0)), color=CENTRE if t < 1 else "ink", width=1.4 if t < 1 else 1.1, dash="dotted" if t < 1 else "solid")
        if t < 1:
            c.segment(at[1] + (0.09, 0), stop(at[1], at["a"]) + (0.09, 0), color="ink", width=1.1)
        for a, b in BONDS:
            c.segment(at[a], stop(at[a], at[b]) if b in WORDS else at[b], color="ink", width=1.1)
            if b in WORDS:
                group(c, at[b], "OH" if b == "O" and t < 1 else "O" if b == "a" and t < 1 else WORDS[b], "left" if at[b][0] < at[a][0] - 0.2 else "right")
        for k in range(1, 6):
            number(c, at[k] + near[k], k, CENTRE if k == 1 else "mutedtext")
        number(c, at[6] + (0, 0.3), 6)
