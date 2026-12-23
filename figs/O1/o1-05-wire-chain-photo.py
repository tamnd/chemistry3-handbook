"""O1, Chapter 5, fig:trn-ten-chains. Ten simulated wire chains: seven draws with return from twenty slips for each chain."""

import numpy as np
from _o1_05 import DEAR, carbons, ends, page, words

from chb.figlib import FULL, figure

H = 2.65
SLIPS = [180] * 14 + [60] * 3 + [-60] * 3
rng = np.random.default_rng(2)
CHAINS = sorted((carbons(rng.choice(SLIPS, 7), 2.0) for _ in range(10)), key=lambda p: ends(p, 10))
FAR = [ends(p, 10) for p in CHAINS]
assert [round(d, 1) for d in FAR] == [6.8, 8.2, 10.0, 11.0, 11.9, 12.4, 12.4, 13.2, 13.2, 14.7]
assert round(float(np.mean(FAR)), 1) == 11.4


@figure("o1-05-wire-chain-photo", size=(FULL, H), aspect="auto", kind="drawing",
        alt="Ten bent wires with nine pieces each, hung side by side from the shortest to the longest. The distances of their ends are 6.8, "
            "8.2, 10.0, 11.0, 11.9, 12.4, 12.4, 13.2, 13.2 and 14.7 centimetres. Only the last wire is fully stretched.")
def wire_chains(c):
    page(c, FULL, H)
    scale = 0.29
    for k, (p, d) in enumerate(zip(CHAINS, FAR, strict=True)):
        x = 0.8 + 1.33 * k
        ex = (p[9] - p[0]) / d
        q = p - p[0]
        side = q - np.outer(q @ ex, ex)
        _, _, axes = np.linalg.svd(side - side.mean(0))
        flat = np.stack([side @ axes[0], -(q @ ex)], axis=1) * scale + (x, 6.3)
        flat[:, 0] += x - (flat[:, 0].min() + flat[:, 0].max()) / 2
        c.path(flat, color="ink", width=1.8)
        for end in (flat[0], flat[-1]):
            c.circle(end, 0.12, fill=DEAR, color="ink", width=0.7)
        words(c, x, 0.4, f"{d:.1f}")
