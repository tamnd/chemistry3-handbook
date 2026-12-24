"""O2, Chapter 14, fig:ser-protease-acts. The stops of a protease with a mark on the road of energy, the still picture of interactive/protease-acts."""

from _o2_14 import CENTRE, ENZYME, IN, OUT, floor, general, mark, move, np, page, serine, words

from chb.figlib import FULL, figure

H = 2.75
STOPS, HILLS = (0.0, 0.62, 0.12, 0.56, -0.12), (1.0, 0.92, 0.9, 0.84)           # heights drawn to show the idea
NAMES = ("chain", "middle", "acyl enzyme", "middle", "free")


def road():
    """The heights of the stops and the hills between them, joined by half waves."""
    y = [STOPS[0]]
    for a, b in zip(HILLS, STOPS[1:], strict=True):
        y += [a, b]
    x, z = [], []
    for k, (a, b) in enumerate(zip(y, y[1:], strict=False)):
        t = np.linspace(0, 1, 24, endpoint=False)
        x.append(k / 2 + t / 2)
        z.append(a + (b - a) * (1 - np.cos(np.pi * t)) / 2)
    return np.append(np.concatenate(x), 4.0), np.append(np.concatenate(z), y[-1])


@figure("o2-14-protease-acts", size=(FULL, H), aspect="auto", kind="energy-profile",
        alt="Left: the third stop. The acyl group with a teal carbon atom sits on the oxygen atom of the serine, and an amine floats away. Right: a road of energy with four hills and five "
            "stops, with the moves A, L, A and L over the hills, and a mark in the valley of the acyl enzyme in the middle.")
def stops(c):
    page(c, FULL, H)
    floor(c, 0.2, 5.0, 1.15, 0.85, name="the enzyme")
    _, at = serine(c, 1.75, 2.1, 0.85, acyl="R", colours={6: IN})
    mark(c, at(2), CENTRE, k=0.6)
    general(c, "[NH2:4][CH3:5]", {4: (0, 0), 5: (0.866, 0.5)}, 3.8, 3.9, names={5: "R'"}, colours={4: OUT}, bond=0.85, anchor=4, h={4: "left"})
    words(c, 2.6, 6.45, "stop 3: serine holds it")
    words(c, 2.6, 5.95, "by an ester bond", CENTRE)
    x, y = road()

    def spot(a, b):
        return np.stack([6.1 + 1.68 * np.asarray(a), 2.2 + 2.9 * np.asarray(b)], axis=-1)

    c.path([(5.75, 1.1), (5.75, 6.6)], color="ink", width=1.0, arrow="->")
    words(c, 5.95, 6.5, "energy", pos="right")
    c.path(spot(x, y), color="ink", width=1.7)
    for k, letter in enumerate("ALAL"):
        p = spot(k + 0.5, HILLS[k])
        move(c, letter, p[0], p[1] + 0.42, 0.22)
        words(c, p[0], 0.95 if k % 2 else 0.95, f"act {k + 1}", "muted")
    p = spot(2, STOPS[2])
    c.circle(p + (0, 0.02), 0.17, color=OUT, fill=OUT, n=40)
    words(c, p[0], p[1] - 0.5, "acyl enzyme", CENTRE)
    words(c, 9.45, 0.4, "the road of the reaction")
