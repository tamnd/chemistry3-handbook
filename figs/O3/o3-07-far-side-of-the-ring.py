"""O3, Chapter 7, fig:ham-far-side. The five bonds from the nitrogen atom of para nitro to the carbon atom that hydroxide attacks."""

import numpy as np
from _o3_07 import CENTRE, FILL, OUT, PULL, figure, page, ring, say, tint


@figure("o3-07-far-side-of-the-ring", size=(4.24, 1.9), aspect="auto", kind="structure",
        alt="Ethyl 4-nitrobenzoate. A coloured band runs from the nitrogen atom over three bonds of the ring to the carbon atom of the C=O "
            "group, with the numbers 1 to 5 at the bonds. A hydroxide ion comes to this carbon atom from below.")
def far_side(c):
    page(c, 4.24, 1.9)
    d, at = ring(c, "ester", 1.0, 2.75, para="NO2", colours={24: PULL}, bond=0.95)
    way = [24, 4, 3, 2, 1, 7]
    c.path([tuple(at(n)) for n in way], color=tint(CENTRE, 0.65), width=8, layer=FILL)
    middle = np.mean([at(n) for n in range(1, 7)], axis=0)
    for k in range(5):
        p, q = np.asarray(at(way[k])), np.asarray(at(way[k + 1]))
        m, u = (p + q) / 2, (q - p) / np.linalg.norm(q - p)
        n = np.array([-u[1], u[0]])
        say(c, *(m + 0.34 * n), str(k + 1), CENTRE)
    assert at(3)[1] > middle[1]
    e = np.asarray(at(7))
    c.arrow((e[0] - 0.25, e[1] - 1.5), (e[0] - 0.04, e[1] - 0.22), color=OUT, width=1.1)
    say(c, e[0] - 0.3, e[1] - 1.8, r"$\mathrm{HO^-}$", OUT)
