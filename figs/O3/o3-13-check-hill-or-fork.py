"""O3, Chapter 13: check hill or fork."""

from _o3_13 import IN, INK, OUT, frame, number, page, profile, words
from chb.figlib import FULL, figure


@figure("o3-13-check-hill-or-fork", size=(FULL, 2.7), aspect="auto", kind="energy-profile",
        alt="Four sketches. 1: two passes of different heights from one valley to P and Q. 2: seen from above, one way over a "
            "pass that splits into two ways to P and Q. 3: a pass, a deep valley, and from it two passes of different heights to "
            "P and Q. 4: a pass, a shallow hollow behind it, and two tiny passes to P and Q.")
def check_hill_or_fork(c):
    page(c, FULL, 2.7)
    for k in range(4):
        x, y = 0.15 + 6.7 * (k % 2), 3.5 - 3.3 * (k // 2)
        frame(c, x, y, x + 6.4, y + 3.1, width=0.6)
        number(c, x + 0.4, y + 2.7, str(k + 1), r=0.22)
    profile(c, [(3.3, 4.7), (2.1, 5.7), (0.9, 4.1)], IN)
    profile(c, [(3.3, 4.7), (4.6, 6.1), (5.9, 4.0)], OUT, dash="dashed")
    words(c, 0.6, 4.05, "P", IN)
    words(c, 6.25, 3.95, "Q", OUT)
    c.path([(7.6, 5.05), (10.2, 5.05)], color=INK, width=1.7)
    c.path([(10.2, 5.05), (11.0, 5.25), (12.4, 5.95)], color=IN, width=1.7, smooth=True)
    c.path([(10.2, 5.05), (11.0, 4.85), (12.4, 4.15)], color=OUT, width=1.7, dash="dashed", smooth=True)
    for s in (-1, 1):
        c.segment((9.0 - 0.13, 5.05 - 0.13 * s), (9.0 + 0.13, 5.05 + 0.13 * s), color="#111827", width=1.6)
    words(c, 9.0, 5.45, "pass")
    words(c, 12.8, 5.95, "P", IN)
    words(c, 12.8, 4.15, "Q", OUT)
    words(c, 9.4, 3.85, "seen from above", "mutedtext")
    profile(c, [(3.1, 0.75), (2.0, 1.8), (0.95, 0.6)], IN)
    profile(c, [(3.1, 0.75), (4.3, 2.3), (5.6, 0.6)], OUT, dash="dashed")
    words(c, 0.6, 0.55, "P", IN)
    words(c, 5.95, 0.55, "Q", OUT)
    words(c, 3.1, 0.43, "deep valley", "mutedtext")
    profile(c, [(9.9, 2.0), (8.9, 2.12), (7.7, 0.6)], IN)
    profile(c, [(9.9, 2.0), (11.0, 2.2), (12.4, 0.6)], OUT, dash="dashed")
    words(c, 7.35, 0.55, "P", IN)
    words(c, 12.75, 0.55, "Q", OUT)
    words(c, 9.9, 1.65, "shallow hollow", "mutedtext")
