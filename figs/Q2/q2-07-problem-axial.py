"""Q2, Chapter 7, fig:cnf-problem-axial. The two chairs of methylcyclohexane, built here from a ring with the radius 1.47 angstroms and corners 0.25 up and down."""
from _q2_07 import EXACT, FULL, GREY, cos, figure, molecule, np, page, radians, sin, words


def chair(upright):
    """The carbon atoms, and the hydrogen atoms at the ends of the other bonds. The axis of the ring points up the page."""
    ring = [np.array([1.47 * cos(radians(60 * i)), 0.25 * (-1) ** i, 1.47 * sin(radians(60 * i))]) for i in range(6)]
    out = [("C", tuple(p)) for p in ring]
    for i, p in enumerate(ring):
        s = (-1) ** i
        up = np.array([0.0, s, 0.0])
        side = np.array([0.943 * cos(radians(60 * i)), -0.333 * s, 0.943 * sin(radians(60 * i))])
        for d, name in ((up, "up"), (side, "side")):
            if i == 0 and (name == "up") == upright:
                m = p + 1.53 * d
                out.append(("C", tuple(m)))
                near = [ring[1] - p, ring[5] - p, side if upright else up]
                out += [("H", tuple(m - 1.09 * v / np.linalg.norm(v))) for v in near]
            else:
                out.append(("H", tuple(p + 1.09 * d)))
    assert len(out) == 21
    return out


@figure("q2-07-problem-axial", size=(FULL * 0.9, 2.7), aspect="auto", kind="molecule-3d",
        alt="Two chairs of methylcyclohexane as balls and sticks. On the left the methyl group points outward, away from the ring. On the right it stands upright, and its hydrogen atoms are near two hydrogen atoms that also stand upright on the same side of the ring.")
def two(c):
    page(c, FULL * 0.9, 2.7)
    molecule(c, chair(False), (3.0, 3.6), scale=0.72, turn=12, tilt=16)
    molecule(c, chair(True), (9.2, 3.6), scale=0.72, turn=12, tilt=16)
    words(c, 3.0, 0.9, "outward")
    words(c, 9.2, 0.9, "upright")
    words(c, 3.0, 0.4, "zero of the energy", color=GREY)
    words(c, 9.2, 0.4, "higher", color=EXACT)
