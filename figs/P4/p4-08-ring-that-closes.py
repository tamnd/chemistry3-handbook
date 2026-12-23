"""P4, Chapter 8, fig:pas-ring-that-closes. Allyl vinyl ether as a chain and as the ring of six atoms at the pass."""

from _p4_08 import BACK, FULL, INK, PASS, SMALL, WAY, math, np, page, text, turn

from chb.figlib import figure

H = 2.1
RED = BACK


def double(c, p, q, side=1.0, dash="solid", color=INK):
    """A second line beside the bond from p to q."""
    p, q = np.array(p), np.array(q)
    u = (q - p) / np.hypot(*(q - p))
    n = side * 0.13 * np.array([-u[1], u[0]])
    c.segment(tuple(p + n + 0.13 * u), tuple(q + n - 0.13 * u), color=color, width=1.4, dash=dash)


@figure("p4-08-ring-that-closes", size=(FULL, H), kind="structure",
        alt="Left, a zigzag chain of six atoms: two carbon atoms with a double bond, oxygen, a carbon atom, and two carbon atoms with a double bond. Round arrows mark the three bonds in the middle. "
            "Right, the same six atoms in a ring. One dashed line closes the ring, and another marks the bond between oxygen and carbon.")
def closes(c):
    page(c, FULL, H)
    e = 1.18
    chain = [(0.7 + i * e * math.cos(math.radians(30)), 2.55 + (e / 2 if i % 2 else 0)) for i in range(6)]
    for i in range(5):
        p, q = np.array(chain[i]), np.array(chain[i + 1])
        u = (q - p) / np.hypot(*(q - p))
        c.segment(tuple(p + (0.24 if i == 2 else 0) * u), tuple(q - (0.24 if i == 1 else 0) * u), color=INK, width=1.6)
    double(c, chain[0], chain[1], -1)
    double(c, chain[4], chain[5], -1)
    c.text(chain[2], "O", pos="center", color=RED)
    for i in (1, 2, 3):
        turn(c, chain[i], chain[i + 1], 0.42)
    text(c, 3.3, 4.75, "the chain")
    text(c, 3.3, 1.2, "three bonds turn", PASS, size=SMALL)
    c.arrow((6.6, 2.85), (7.6, 2.85), color=INK, width=1.2)
    o, r = np.array([10.4, 2.75]), 1.2
    at = {k: o + r * np.array([math.cos(math.radians(a)), math.sin(math.radians(a))]) for k, a in ((1, 240), (2, 180), (3, 120), (4, 60), (5, 0), (6, 300))}
    for i, j in ((1, 2), (2, 3), (4, 5), (5, 6)):
        p, q = at[i], at[j]
        u = (q - p) / np.hypot(*(q - p))
        c.segment(tuple(p), tuple(q - (0.24 if j == 3 else 0) * u), color=INK, width=1.6)
        double(c, p, q - (0.12 if j == 3 else 0) * u, -1 if i < 4 else -1, "dashed")
    c.segment(tuple(at[3] + (0.24, 0)), tuple(at[4]), color=RED, width=1.8, dash="dashed")
    c.segment(tuple(at[1]), tuple(at[6]), color=WAY, width=1.8, dash="dashed")
    c.text(tuple(at[3]), "O", pos="center", color=RED)
    text(c, 10.4, 4.75, "the pass")
    c.text(tuple((at[3] + at[4]) / 2), "breaks", pos="above", gap=4, size=SMALL, color=RED)
    c.text(tuple((at[1] + at[6]) / 2), "forms", pos="below", gap=4, size=SMALL, color=WAY)
    text(c, 10.4, 0.7, "nothing turns", PASS, size=SMALL)
