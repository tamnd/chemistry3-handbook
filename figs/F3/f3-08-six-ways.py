"""F3, Chapter 8, fig:two-six-ways. Four fillings, two and two: all six ways, with the gap of each."""

import itertools

from _f3_08 import FROM_OTHERS, GAP, MADE, OTHER, deals, mean, tint

from chb.figlib import WIDE, figure

OXIDE, NITRITE = FROM_OTHERS[:2], FROM_OTHERS[2:]
REAL = 1000 * (mean(OXIDE) - mean(NITRITE))
assert f"{REAL:.2f}" in ("0.35", "0.36") and abs(REAL - 0.355) < 1e-9
WAYS = []
for hand in itertools.combinations(range(4), 2):
    a = [FROM_OTHERS[i] for i in hand]
    b = [FROM_OTHERS[i] for i in range(4) if i not in hand]
    WAYS.append((1000 * (mean(a) - mean(b)), a, b))
WAYS.sort(reverse=True)
assert [abs(w[0] - REAL) < 1e-9 for w in WAYS] == [False, True, False, False, False, False]
assert sum(abs(w[0]) >= REAL - 1e-9 for w in WAYS) == 4 == sum(abs(1000 * g) >= REAL - 1e-9 for g in deals(NITRITE, OXIDE))


@figure("f3-08-six-ways", size=(WIDE, 2.5), kind="graph",
        alt="Six rows. Each row has two cards called nitrous oxide, two cards called ammonium nitrite, and a bar for the gap "
            "between their means. From top to bottom the gaps are 0.555, 0.355, 0.155, minus 0.155, minus 0.355 and minus 0.555 "
            "milligrams. A frame marks the second row, the real one.")
def six_ways(c):
    c.view(-0.4, 12.6, 0.0, 7.6)
    c.text((1.05, 7.25), "nitrous oxide", pos="center", color=MADE)
    c.text((4.15, 7.25), "ammonium nitrite", pos="center", color=OTHER)
    c.text((9.0, 7.25), "gap, mg", pos="center", color=GAP)
    c.path([(9.0, 0.4), (9.0, 6.85)], width=0.7)
    for k, (g, a, b) in enumerate(WAYS):
        y = 6.2 - 1.12 * k
        for x, hand, colour in ((0.0, a, MADE), (3.1, b, OTHER)):
            for j, m in enumerate(hand):
                x0 = x + 1.08 * j
                c.rounded_rect(x0, y - 0.38, x0 + 0.98, y + 0.38, 0.08, fill=tint(colour, 0.8), color=colour, width=0.7)
                c.text((x0 + 0.49, y), f"{1000 * (m - 2.298):.2f}", pos="center", gap=0, size="footnotesize")
        w = 3.4 * g
        c.polygon([(9, y - 0.24), (9 + w, y - 0.24), (9 + w, y + 0.24), (9, y + 0.24)], fill=GAP if abs(g) >= REAL - 1e-9 else tint(GAP, 0.6),
                  color=GAP, width=0.4)
        c.text((9 + w, y), f"{g:+.3f}".replace("-", "\u2212"), pos="right" if g > 0 else "left", gap=3, size="footnotesize", color=GAP)
    y = 6.2 - 1.12
    c.rounded_rect(-0.25, y - 0.53, 12.4, y + 0.53, 0.1, width=1.2, color="ink")
