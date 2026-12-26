"""B3, Chapter 2, fig:dhm-stiff-then-soft. A thread with a persistence length of 50 nm, a piece of 10 nm, of 100 nm and of 1000 nm, each with its own scale. Every step is turned a little by chance; for each panel the piece is taken whose end-to-end distance is nearest to the mean of 400 pieces."""

import numpy as np
from _b3 import DNA, EDGE, page
from _b3_01 import panel, words
from _b3_02 import walk
from _b3_numbers import STIFF, WIDTH
from chb.figlib import FULL, figure


@figure("b3-02-stiff-then-soft", size=(FULL, 2.55), aspect="auto", kind="drawing",
        alt="Three panels with scale bars of 5, 50 and 200 nanometres. The piece of 10 nanometres is a thick rod, almost straight. The piece of 100 nanometres is a thinner rod with a gentle bend. The piece of 1 micrometre is a thin thread with many curls.")
def stiff_then_soft(c):
    page(c, FULL, 2.55)
    for k, (length, name, bar, bar_name) in enumerate(((10, "10 nm", 5, "5 nm"), (100, "100 nm", 50, "50 nm"), (1000, "1 µm", 200, "200 nm"))):
        x0, wide, high = 0.1 + 4.47 * k, 4.3, 3.7
        panel(c, x0, 1.0, x0 + wide, 1.0 + 4.5, pale=0.98)
        many = [walk(200, STIFF, length / 200, 100 * k + seed) for seed in range(400)]
        far = np.array([np.linalg.norm(w[-1]) for w in many])
        way = many[int(np.argmin(abs(far - far.mean())))]
        if k == 0:                                     # the short piece: without its wiggles, which are smaller than it is thick, and level
            many = [walk(320, STIFF, length / 200, seed) for seed in range(400)]
            soft = [np.array([w[i:i + 120].mean(axis=0) for i in range(201)]) for w in many]
            ends = [np.arctan2(*(w[-1] - w[-9])[::-1]) - np.arctan2(*(w[8] - w[0])[::-1]) for w in soft]
            way = soft[int(np.argsort(np.abs(ends))[200])]
            turn = -np.arctan2(way[-1][1], way[-1][0])
            way = way @ np.array([[np.cos(turn), np.sin(turn)], [-np.sin(turn), np.cos(turn)]])
        a, b = way.min(axis=0), way.max(axis=0)
        scale = min((wide - 0.9) / (b - a)[0], (high - 0.9) / max((b - a)[1], 1e-9), 3.4 / length * (1 if k == 0 else 1.3 if k == 1 else 4))
        mid = (a + b) / 2
        c.path([(x0 + wide / 2 + scale * (p[0] - mid[0]), 3.55 + scale * (p[1] - mid[1])) for p in way], color=DNA, width=max(1.1, WIDTH * scale * 72.27 / 2.54))
        c.segment((x0 + 0.25, 1.3), (x0 + 0.25 + bar * scale, 1.3), color=EDGE, width=1.3)
        words(c, x0 + 0.35 + bar * scale, 1.3, bar_name, "right", "mutedtext")
        words(c, x0 + wide / 2, 0.5, name)
