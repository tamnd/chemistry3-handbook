"""P1, Chapter 11, fig:sha-problem-shapes. Six models without names and without their lone pairs, for a problem."""

import numpy as np

from chb.figlib import FULL, domains, figure

SIX = (("a", 4, 1, 26, 10), ("b", 6, 2, 25, 18), ("c", 5, 2, 12, 8), ("d", 6, 1, 25, 14), ("e", 5, 1, 30, 14), ("f", 4, 2, 26, 6))


@figure("p1-11-problem-shapes", size=(FULL, 2.9), kind="molecule-3d",
        alt="Six models with a grey ball A in the middle and white balls X. (a) Three X form a low pyramid with A. (b) Four X at "
            "the corners of a flat square. (c) Three X as a letter T. (d) Four X on a square and one above it. (e) Two X "
            "almost in one line and two more on one side. (f) Two X at an angle.")
def problem_shapes(c):
    for k, (letter, n, lone, turn, tilt) in enumerate(SIX):
        at = (3.6 * (k % 3), -2.75 * (k // 3))
        places = np.concatenate(domains.directions(n, lone)) * ((1, -1, 1) if letter == "d" else 1)
        domains.groups(c, n, lone, places=places, turn=turn, tilt=tilt, scale=0.62, at=at, lobes=False)
        c.text((at[0] - 1.45, at[1] + 0.95), f"({letter})", pos="center")
