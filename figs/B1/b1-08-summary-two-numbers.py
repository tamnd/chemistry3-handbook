"""B1, Chapter 8, fig:mmk-summary. The chapter on one card."""

import numpy as np
from _b1 import PROTEIN, STRUT, page
from _b1_08 import dot, enzyme, guest, law, letter, line, say
from chb.figlib import FULL, figure


@figure("b1-08-summary-two-numbers", size=(FULL, 3.5), kind="drawing",
        alt="One card. Above left, three rows of four pockets: one full, two full, three full. Above right, the curve between its slanted line and its level line, with half of the height at K M. Below left, what K M and "
            "k cat say. Below right, the four ends of the law: much enzyme, the first moment, an S, a dying enzyme.")
def draw(c):
    page(c, FULL, 3.5)
    c.rounded_rect(0.1, 0.1, 13.36, 8.79, 0.2, color="muted", width=0.9, fill="#FBFCFC")
    c.segment((0.4, 3.55), (13.06, 3.55), color="light", width=0.9)
    rng = np.random.default_rng(4)
    for k, (full, words) in enumerate(((1, r"$\frac{1}{3}\,K_\mathrm{M}$"), (2, r"$K_\mathrm{M}$"), (3, r"$3\,K_\mathrm{M}$"))):
        y = 7.9 - 1.5 * k
        assert abs(4 * law((1 / 3, 1, 3)[k]) - full) < 1e-9
        for i in range(4):
            enzyme(c, 0.95 + 1.02 * i, y, 0.42, float(rng.uniform(40, 140)), "S" if i < full else None, k=0.45 if i < full else 0.82)
        c.text((4.75, y), words, pos="right", gap=0)
    x0, y0, w, h = 7.3, 4.45, 5.3, 3.4

    def at(s, r):
        return x0 + w * s / 6, y0 + h * r
    c.path([(x0, y0 + h + 0.55), (x0, y0), (x0 + w, y0)], width=1.0)
    c.segment(at(0, 0), at(1.12, 1.12), width=1.0, dash="dashed")
    c.segment(at(0, 1), at(6, 1), width=1.0, dash="dashed")
    line(c, at, law, 0, 6, PROTEIN, 2.3, power=1.6)
    c.path([at(0, 0.5), at(1, 0.5), at(1, 0)], color="muted", width=0.9, dash="dotted")
    dot(c, at(1, 0.5), "ink", 0.1)
    c.text(at(1, 0), r"$K_\mathrm{M}$", pos="below", gap=4)
    c.text(at(0, 1), r"$r_\mathrm{max}$", pos="left", gap=4)
    c.text(at(3.7, 0.38), r"$r = \displaystyle\frac{r_\mathrm{max}[\mathrm{S}]}{K_\mathrm{M}+[\mathrm{S}]}$")
    say(c, (x0 + w - 0.8, y0), "substrate", "below", "mutedtext", gap=4)
    for k, (name, words) in enumerate(((r"$K_\mathrm{M}$", "substrate for half of the pockets"), (r"$k_\mathrm{cat}$", "acts of a full pocket in a second"),
                                       (r"$k_\mathrm{cat}/K_\mathrm{M}$", "how often a meeting counts"))):
        y = 2.95 - 0.95 * k
        c.text((0.5, y), name, pos="right", gap=0)
        c.text((2.15, y), STRUT + words, pos="right", gap=0)
    for k, words in enumerate(("much enzyme", "the first moment", "seats that work together", "a dying enzyme")):
        y = 2.45 - 0.62 * k
        letter(c, 8.6, y, "abcd"[k])
        say(c, (9.0, y), words, gap=0)
    say(c, (8.6, 3.12), "The law ends with", "right", "mutedtext", gap=0)
