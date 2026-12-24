"""O2, Chapter 1, fig:mov-angle. Four frames of a film from crystals: the partner comes nearer, and the carbon atom leaves its plane. Our own drawing."""

import math

import numpy as np
from _o2 import CENTRE, IN, page
from _o2_01 import GREY, ink, say

from chb.figlib import FULL, figure

H = 2.05
FRAMES = ((2.9, 0.0, 1.0), (2.5, 0.05, 1.02), (2.0, 0.17, 1.07), (1.5, 0.38, 1.17))      # distance of N, height of C, length of C=O; for the eye only


@figure("o2-01-angle-of-approach", size=(FULL, H), aspect="auto", kind="mechanism",
        alt="Four frames from left to right. In each one a C=O group is seen from the edge and a nitrogen atom with a lone pair stands above the carbon atom. From frame to frame nitrogen is nearer, "
            "the carbon atom stands a little higher out of the plane of its three neighbours, and the bond to oxygen is a little longer. An arrow says: this is how the frames are put in order.")
def film(c):
    page(c, FULL, H)
    for k, (far, up, long) in enumerate(FRAMES):
        x = 0.1 + 3.35 * k
        c.rounded_rect(x, 0.95, x + 3.2, 5.05, 0.12, color="light", width=0.8, fill="white")
        C = np.array([x + 1.35, 1.75 + 0.0])
        c.segment((x + 0.25, C[1]), (x + 2.95, C[1]), color=GREY, width=0.7, dash="dashed")
        P = C + (0, up)
        O = np.array([C[0] + 1.15 * long, C[1]])
        L = np.array([C[0] - 0.75, C[1]])
        N = P + 0.92 * far * np.array([math.cos(math.radians(105)), math.sin(math.radians(105))])
        u = (P - N) / np.linalg.norm(P - N)
        n = np.array([-u[1], u[0]])
        c.segment(N, P, color=IN, width=1.6 if k == 3 else 0.9, dash="solid" if k == 3 else "dotted")
        c.segment(L, P, color="ink", width=1.2)
        d = (O - P) / np.linalg.norm(O - P)
        m = np.array([-d[1], d[0]])
        for s in (-0.05, 0.05):
            c.segment(P + s * m, O + s * m, color="ink", width=1.0, dash="dashed" if s > 0 and k == 3 else "solid")
        for p, r, name in ((N, 0.24, "N"), (P, 0.22, "C"), (O, 0.22, "O"), (L, 0.16, "")):
            c.circle(p, r, color="ink", width=0.8, fill="white")
            if name:
                c.label(p, f"\\scriptstyle\\mathrm{{{name}}}", pos="center", color=ink(name) if name != "C" else "ink")
        if k < 3:
            for s in (0.07, -0.07):
                c.circle(N + 0.36 * u + s * n, 0.035, color=None, fill=IN)
        say(c, x + 2.8, 4.65, str(k + 1), "mutedtext")
    c.arrow((3.0, 0.45), (10.5, 0.45), color="muted", width=0.9)
    say(c, 0.1, 0.45, "N far from C", pos="right")
    say(c, 10.75, 0.45, "N near to C", pos="right")
