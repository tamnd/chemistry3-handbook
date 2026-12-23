"""O1, Chapter 1, fig:car-two-questions. Four substances in air, a small path for each, and the answers to the two questions."""

import numpy as np
from _o1_01 import CENTRE, OUT, STRUT, WRONG, page

from chb.figlib import FULL, figure

ROWS = (("olive oil", "", 0.85, -0.85, "high", "low: much heat", "lasts for months"), (r"$\mathrm{Si_2H_6}$", "", 0.12, -0.85, "low", "low: much heat", "can catch fire by itself"),
        ("sand", "", 0.75, 0.5, "no way down", "there is none", "stays"), (r"nitrogen", "with oxygen", 0.95, 0.55, "high", "higher than the start", "stays"))


@figure("o1-01-two-questions", size=(FULL, 2.95), aspect="auto", kind="drawing",
        alt="A table with four rows and a small path in each. Olive oil: a high hill, a low valley, it lasts for months. Disilane: a low hill, a low valley, it can catch "
            "fire by itself. Sand: no valley, it stays. Nitrogen with oxygen: a high hill, and the end lies higher than the start, it stays.")
def questions(c):
    page(c, FULL, 2.95)
    top, h = 6.75, 1.55
    for x, words, colour in ((3.9, "the path", "mutedtext"), (6.85, "the hill", WRONG), (9.25, "the valley", OUT), (12.0, "in air", CENTRE)):
        c.text((x, 7.15), STRUT + words, color=colour)
    for j, (name, more, hill, low, a, b, d) in enumerate(ROWS):
        y = top - h * j
        c.segment((0.1, y), (13.36, y), color="light" if j else "muted", width=0.8)
        m = y - h / 2
        c.text((0.15, m + (0.2 if more else 0)), name if "$" in name else STRUT + name, pos="right", gap=0)
        if more:
            c.text((0.15, m - 0.22), STRUT + more, pos="right", gap=0)
        s = m - 0.12 if low > 0 else m + 0.1             # the height of the shelf
        k = 0.55
        t = np.linspace(0, 1, 40)
        up = [(3.35 + 0.65 * u, s + k * hill * (1 - np.cos(np.pi * u)) / 2) for u in t]
        down = [(4.0 + 0.75 * u, s + k * (hill + (low - hill) * (1 - np.cos(np.pi * u)) / 2)) for u in t]
        c.segment((2.6, s), (4.9, s), color="muted", width=0.5, dash="dotted")
        c.path([(2.6, s), *up, *down, (5.3, s + k * low)], color=CENTRE, width=1.6)
        c.circle((2.85, s + 0.09), 0.08, n=20, fill="ink", color=None)
        for x, words in ((6.85, a), (9.25, b), (12.0, d)):
            if len(words) > 18:
                cut = words.rfind(" ", 0, 14)
                c.text((x, m + 0.21), STRUT + words[:cut])
                c.text((x, m - 0.21), STRUT + words[cut + 1:])
            else:
                c.text((x, m), STRUT + words)
    c.segment((0.1, top - 4 * h), (13.36, top - 4 * h), color="muted", width=0.8)
    c.text((13.36, 0.25), STRUT + "drawn, not measured", pos="left", gap=0, color="mutedtext")
