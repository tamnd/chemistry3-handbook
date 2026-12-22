"""P2, Chapter 5, fig:far-q-against-k. The quotient of three mixtures of N2O4 and NO2 against K = 0.148 on a log line."""

import math

from _p2_05 import BACKWARD, K_SPLIT

from chb.figlib import FULL, figure

# partial pressures of N2O4 and NO2 in bar
MIXES = ((0.90, 0.10), (0.682, 0.318), (0.10, 0.90))
Q = [b * b / a for a, b in MIXES]
assert [f"{q:.3f}" for q in Q] == ["0.011", "0.148", "8.100"]


@figure("p2-05-q-against-k", size=(FULL, 2.3), aspect="auto", kind="graph",
        alt="Three number lines from 0.001 to 100 on a log scale, with K at 0.148 marked on each. In the first the quotient is "
            "0.011 and an arrow goes right to K: more NO2 forms. In the second it is at K and nothing changes. In the third it is "
            "8.1 and an arrow goes left to K: more N2O4 forms.")
def q_against_k(c):
    c.view(-5.6, 5.6, -0.6, 6.4)
    k = math.log10(K_SPLIT)
    c.segment((k, 0.55), (k, 5.9), color="muted", width=0.9, dash="dashed")
    c.label((k, 5.9), "K = 0.148", pos="above", gap=3)
    for y, q, words in zip((4.8, 2.8, 0.8), Q, ("more $\\mathrm{NO_2}$", "no change", "more $\\mathrm{N_2O_4}$"), strict=True):
        x = math.log10(q)
        c.path([(-3, y), (2, y)], width=0.7)
        for e in range(-3, 3):
            c.tick((e, y), (0, 1), 4)
            if y < 1:
                c.label((e, y), f"10^{{{e}}}" if e else "1", pos="below", gap=6)
        if abs(x - k) > 0.05:
            col = "accent" if x < k else BACKWARD
            c.arrow((x, y + 0.35), (k + (0.06 if x > k else -0.06), y + 0.35), color=col, width=1.6)
        c.point((x, y), r=2.8)
        c.label((-3.2, y), f"Q_\\mathrm{{r}} = {q:.3f}" if q < 1 else f"Q_\\mathrm{{r}} = {q:.1f}", pos="left")
        c.text((2.25, y), words, pos="right", gap=0)
