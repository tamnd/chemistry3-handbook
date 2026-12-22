"""F1, Chapter 1, fig:uni-two-answers. The time for one centimetre from the numbers of Anna and Ben, on a scale of powers of ten."""

import math

from _f1_01 import D25, DIFFUSION, LIGHT, UNIT, WHOLE

from chb.figlib import FULL, figure

ANNA, BEN, RAY = 1e-4 / (DIFFUSION[25] * 1e9), 1e-4 / D25, 0.01 / LIGHT
assert 765 < RAY / ANNA < 767 and round(BEN / 3600) == 12
NAMES = {-15: "1 fs", -12: "1 ps", -9: "1 ns", -6: "1 µs", -3: "1 ms", 0: "1 s", 3: "1000 s", 6: "12 days"}


@figure("f1-01-two-answers", size=(FULL, 1.6), kind="graph",
        alt="A scale of times from one femtosecond to about 12 days, with a mark for each factor of a thousand. Anna's time for one "
            "centimetre stands at 0.04 picoseconds. The time that light needs for one centimetre stands to the right of it, at 33 "
            "picoseconds. Ben's time stands near the right end, at 12 hours.")
def two_answers(c):
    c.fixed = 1.0
    k = 12.1 / 21

    def at(t):
        return 0.55 + k * (math.log10(t) + 15)

    c.segment((0.2, 0), (13.1, 0), color="ink", width=1.2)
    for p, name in NAMES.items():
        c.segment((at(10.0 ** p), -0.12), (at(10.0 ** p), 0.12), color="ink", width=1.0)
        c.text((at(10.0 ** p), -0.5), name, pos="center")
    for t, top, words, colour in ((ANNA, 0.9, "Anna", UNIT), (RAY, 1.75, "light needs this for 1 cm", "ink"), (BEN, 0.9, "Ben: 12 h", WHOLE)):
        c.segment((at(t), 0), (at(t), top), color=colour, width=1.8)
        c.circle((at(t), 0), 0.1, fill=colour, color="none")
        c.text((at(t), top + 0.35), words, pos="center", color=colour)
