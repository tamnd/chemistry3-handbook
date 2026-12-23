"""O1, Chapter 9, fig:eli-problem-judge. Three drawings of one E2 step, for a problem: one is right and two are wrong."""

import numpy as np
from _o1 import bent
from _o1_09 import arrow, page, words

from chb.figlib import FULL, figure


def dots(c, p):
    for d in (-0.07, 0.07):
        c.circle((p[0] + d, p[1]), 0.035, n=12, fill="ink", color=None)


@figure("o1-09-problem-three-e2", size=(FULL, 3.1), kind="drawing",
        alt="Three drawings of 2-bromopropane with ethoxide, each with the products below. A: an arrow from the pair of the oxygen atom to H, one from the C-H bond to the C-C bond, one from the C-Br bond to Br. "
            "B: the first arrow goes from H to the oxygen atom; the two others are the same as in A. C: the first two arrows as in A and no third one; in the product the carbon atom with the double bond still holds Br.")
def judge(c):
    page(c, FULL, 3.1)
    for k, name in enumerate("ABC"):
        x, y = 0.75 + 4.5 * k, 4.4
        a, b, e = np.array([x, y]), np.array([x + 1.25, y]), np.array([x + 2.45, y])
        c.label(a, r"\mathrm{H_2C}", pos="center")
        c.label(b, r"\mathrm{CH}", pos="center")
        c.label(e, r"\mathrm{CH_3}", pos="center")
        c.segment(a + [0.36, 0], b - [0.27, 0], color="ink", width=1.1)
        c.segment(b + [0.27, 0], e - [0.33, 0], color="ink", width=1.1)
        br, h, o = b - [0.09, 1.05], a + [0.1, 1.05], a + [1.15, 2.1]
        c.segment(b - [0.09, 0.2], br + [0, 0.2], color="ink", width=1.1)
        c.segment(a + [0.1, 0.2], h - [0, 0.2], color="ink", width=1.1)
        c.label(br, r"\mathrm{Br}", pos="center")
        c.label(h, r"\mathrm{H}", pos="center")
        c.label(o, r"\mathrm{{}^-O}", pos="center")
        c.label(o + [1.0, 0], r"\mathrm{CH_2CH_3}", pos="center")
        c.segment(o + [0.24, -0.02], o + [0.42, -0.02], color="ink", width=1.0)
        lone = o + [0.08, -0.27]
        dots(c, lone)
        if name == "B":
            bent(c, h + [0.08, 0.2], o - [0.3, 0.06], 0.25, "accent")
        else:
            bent(c, lone - [0.03, 0.08], h + [0.2, 0.06], -0.3, "accent")
        bent(c, h - [-0.06, 0.52], (a + b) / 2 + [0.05, 0.08], 0.2, "accent")
        if name != "C":
            bent(c, (b + br) / 2 + [0.0, 0.05], br + [0.26, 0.1], 0.28, "accent")
        arrow(c, (x + 1.15, 2.85), (x + 1.15, 2.2))
        a, b, e = a - [0, 2.95], b - [0, 2.95], e - [0, 2.95]
        c.label(a, r"\mathrm{H_2C}", pos="center")
        c.label(b, r"\mathrm{CH}", pos="center")
        c.label(e, r"\mathrm{CH_3}", pos="center")
        for d in (-0.05, 0.05):
            c.segment(a + [0.36, d], b - [0.27, -d], color="ink", width=1.1)
        c.segment(b + [0.27, 0], e - [0.33, 0], color="ink", width=1.1)
        if name == "C":
            c.segment(b - [0.09, 0.2], b - [0.09, 0.62], color="ink", width=1.1)
            c.label(b - [0.09, 0.82], r"\mathrm{Br}", pos="center")
        else:
            c.label(b - [0.0, 0.85], r"\mathrm{HOCH_2CH_3\ \ \ \ Br^-}", pos="center")
        words(c, x - 0.45, 7.35, name)
    for x in (4.45, 8.95):
        c.segment((x, 0.3), (x, 7.5), color="light", width=0.7)
