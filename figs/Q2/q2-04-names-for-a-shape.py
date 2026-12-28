"""Q2, Chapter 4, fig:min-names. The 8 lengths, 13 angles and 12 twists of ethanol."""
from _q2_04 import BAD, FULL, HYBRID, SLOPE, STRUT, ball, figure, lines, math, np, page

ATOMS = (("C", 0, 0), ("C", 1.15, 0), ("O", 2.3, 0), ("H", -0.95, 0), ("H", 0, 0.95), ("H", 0, -0.95), ("H", 1.15, 0.95), ("H", 1.15, -0.95), ("H", 2.95, 0.7))
BONDS = ((0, 1), (1, 2), (0, 3), (0, 4), (0, 5), (1, 6), (1, 7), (2, 8))


def pairs():
    """Angles at each atom and twists round each inner bond, counted from the bonds."""
    near = [sum(i in b for b in BONDS) for i in range(len(ATOMS))]
    return [n * (n - 1) // 2 for n in near], [(near[a] - 1) * (near[b] - 1) for a, b in BONDS]


@figure("q2-04-names-for-a-shape", size=(FULL, 1.85), kind="drawing",
        alt="Ethanol drawn flat three times. In the first drawing the eight bonds are blue. In the second one the two carbon atoms carry the number 6 and the oxygen atom the number 1 for their angles. In the third one a round arrow at the C-C bond carries the number 9 and one at the C-O bond the number 3.")
def drawing(c):
    page(c, FULL, 1.85)
    angles, twists = pairs()
    assert len(BONDS) == 8 and sum(angles) == 13 and sum(twists) == 12 and 8 + 13 + 12 == 33
    for i, (words, color) in enumerate((("8 lengths", HYBRID), ("6 + 6 + 1 = 13 angles", BAD), ("9 + 3 = 12 twists", SLOPE))):
        at = np.array([1.25 + 4.5 * i, 2.75])
        p = [at + (x, y) for _, x, y in ATOMS]
        for a, b in BONDS:
            c.segment(p[a], p[b], color=color if i == 0 else "ink", width=3.0 if i == 0 else 1.6)
        if i == 1:
            for k, n in ((0, 6), (1, 6), (2, 1)):
                w = [math.degrees(math.atan2(*(p[b if a == k else a] - p[k])[::-1])) % 360 for a, b in BONDS if k in (a, b)]
                w.sort()
                for s, t in zip(w, [*w[1:], w[0] + 360], strict=True):
                    if t - s < 170:
                        c.arc(p[k], 0.45, s, t, color=color, width=1.6)
                c.text(p[k] + ((0.33, 0.68) if n == 6 else (-0.05, -0.55)), STRUT + str(n), gap=0, color=color)
        if i == 2:
            for a, b, n in ((0, 1, 9), (1, 2, 3)):
                m = (p[a] + p[b]) / 2
                c.path([m + (0.13 * math.cos(s), 0.36 * math.sin(s)) for s in np.linspace(-2.3, 2.6, 30)], color=color, width=1.6, arrow="->")
                c.text(m + (0, 0.68), STRUT + str(n), gap=0, color=color)
        for (s, _, _), q in zip(ATOMS, p, strict=True):
            ball(c, q, s, 0.25 if s != "H" else 0.19)
        lines(c, at[0] + 1.0, 0.75, words, color=color)
