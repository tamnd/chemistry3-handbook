"""A1, Chapter 3, fig:std-air. Two crystals in the same air. From one more water leaves than arrives, on the other one more arrives."""

import numpy as np
from _a1_03 import STRUT, page

from chb.figlib import FULL, figure, particles

IN, OUT = "#1D4ED8", "#B45309"


@figure("a1-03-air-visits-the-powder", size=(FULL, 2.45), aspect="auto", kind="particles",
        alt="Two boxes with the same air above a crystal. Left, the crystal has water molecules inside, six arrows go up and two go down: it gives water. Right, a crystal under a "
            "film of liquid water, two arrows go up and six go down: it takes water.")
def air(c):
    page(c, FULL, 2.45)
    for side, x0 in enumerate((0.1, 6.88)):
        x1, y0, y1 = x0 + 6.45, 0.75, 6.0
        top = 2.55 if side == 0 else 2.0
        c.polygon([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], fill="#F6FAFC", color="muted", width=0.9)
        c.polygon([(x0 + 0.02, y0 + 0.02), (x1 - 0.02, y0 + 0.02), (x1 - 0.02, top), (x0 + 0.02, top)], fill="#F1EFE6", color=None)
        for j in range(4 if side == 0 else 3):
            for i in range(15):
                x, y = x0 + 0.3 + 0.418 * i, y0 + 0.24 + 0.43 * j
                if side == 0 and (i + 2 * j) % 3 != 0:
                    particles.molecule(c, (x, y), "H2O", r=0.105, turn=180.0 * ((i + j) % 2))
                else:
                    big = (i + j) % 2 == 0
                    c.circle((x, y), 0.18 if big else 0.13, n=22, fill="#C7D7E6" if big else "#E4C9A6", color="#6B7280", width=0.5)
        rng = np.random.default_rng(3)
        if side == 1:
            c.polygon([(x0 + 0.02, top), (x1 - 0.02, top), (x1 - 0.02, 2.95), (x0 + 0.02, 2.95)], fill="#CFE5F0", color=None)
            for i in range(14):
                spot = (x0 + 0.35 + 0.44 * i, 2.28 + 0.36 * (i % 2))
                if i in (3, 8, 12):
                    c.circle(spot, 0.18 if i == 8 else 0.13, n=22, fill="#C7D7E6" if i == 8 else "#E4C9A6", color="#6B7280", width=0.5)
                else:
                    particles.molecule(c, spot, "H2O", r=0.13, turn=float(rng.uniform(0, 360)))
        edge = 2.55 if side == 0 else 2.95
        for x, y in ((0.6, 5.5), (1.75, 4.95), (2.9, 5.45), (4.0, 4.9), (5.1, 5.5), (6.0, 4.95)):
            particles.molecule(c, (x0 + x, y), "H2O", r=0.16, turn=float(rng.uniform(0, 360)))
        ways = "oioooioo" if side == 0 else "ioiiioii"
        for k, w in enumerate(ways):
            x = x0 + 0.6 + 0.75 * k
            p, q = (x, edge + 0.1), (x, edge + 1.25)
            c.arrow(p, q, color=OUT, width=1.7) if w == "o" else c.arrow(q, p, color=IN, width=1.7)
        c.text((x0 + 3.22, 0.35), STRUT + ("more leaves than arrives" if side == 0 else "more arrives than leaves"), color=OUT if side == 0 else IN)
