"""P5, Chapter 9, fig:cfl-shadow. Beta-carotene to scale with its shadow for light of 451 nm."""

import math

from _p5_09 import FULL, SHADOW, W, dye, figure, page, say

H = 2.0
NM = 3.95                                           # centimetres on the page for one nanometre
BOND = 0.142                                        # nm, the mean of the bonds in the row


def half():
    """The atoms from the middle of the molecule to its ring, in nm, and the bonds as (a, b, double)."""
    dx, dy = BOND * math.cos(math.pi / 6), BOND * math.sin(math.pi / 6)
    chain = [((k + 0.5) * dx, (0.5 if k % 2 else -0.5) * dy) for k in range(10)]          # C15 ... C6
    bonds = [(chain[k], chain[k + 1], k % 2 == 1) for k in range(9)]
    for k in (2, 6):                                                                       # a methyl group at C13 and at C9
        x, y = chain[k]
        bonds.append(((x, y), (x, y - 0.15 if y < 0 else y + 0.15), False))
    x, y = chain[9]
    r, up = 0.146, 1 if y > 0 else -1
    mid = (x + r * math.cos(math.pi / 6), y + up * r * 0.5)
    ring = [(mid[0] + r * math.cos(math.radians(210 + 60 * k)), mid[1] + up * r * math.sin(math.radians(210 + 60 * k))) for k in range(6)]
    for k in range(6):
        bonds.append((ring[k], ring[(k + 1) % 6], k == 5))
    a, b = ring[5], ring[1]
    bonds.append((a, (a[0] - 0.13, a[1] + up * 0.075), False))
    bonds.append((b, (b[0] - 0.09, b[1] - up * 0.12), False))
    bonds.append((b, (b[0] + 0.09, b[1] - up * 0.12), False))
    return bonds


@figure("p5-09-shadow-of-a-dye", size=(FULL, H), kind="structure",
        alt="The long molecule beta-carotene as a zigzag of carbon atoms with a ring at each end, about three nanometres long. A dark disc in the middle has a radius of 130 picometres. It covers about two bonds of the chain.")
def draw(c):
    page(c, FULL, H)
    x0, y0 = W / 2, 2.85
    r = math.sqrt(dye("beta_carotene").max() * SHADOW * 1e14 / math.pi)
    c.circle((x0, y0), r * NM, color="ink", width=0.6, fill="#C9CDD3", layer=1)
    for s in (1, -1):
        for a, b, double in half():
            p, q = (x0 + s * NM * a[0], y0 + s * NM * a[1]), (x0 + s * NM * b[0], y0 + s * NM * b[1])
            d = math.dist(p, q)
            n = (-(q[1] - p[1]) / d, (q[0] - p[0]) / d)
            for k in ((-0.045, 0.045) if double else (0,)):
                c.segment((p[0] + k * n[0], p[1] + k * n[1]), (q[0] + k * n[0], q[1] + k * n[1]), width=1.3)
    k = BOND * NM * math.cos(math.pi / 6) / 2
    e = BOND * NM * 0.25
    for t in (-0.045, 0.045):
        c.segment((x0 - k, y0 + e + t), (x0 + k, y0 - e + t), width=1.3)
    c.segment((x0 + 0.2, y0 + 0.42), (x0 + 1.0, y0 + 1.3), color="mutedtext", width=0.5)
    say(c, x0 + 1.05, y0 + 1.4, "shadow for one photon of 451 nm")
    c.segment((0.6, 0.75), (0.6 + NM, 0.75), width=1.2)
    for x in (0.6, 0.6 + NM):
        c.segment((x, 0.65), (x, 0.85), width=1.2)
    say(c, 0.6 + NM + 0.15, 0.75, "1 nm")
    say(c, W - 0.3, 0.75, "drawn flat; carbon atoms at the corners", pos="left", color="mutedtext")
