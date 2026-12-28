"""M2, Chapter 14, fig:flp-check-plane. A flat twin of atoms. Which of the four lines is the shared plane? It is L."""

from _m2_14 import (
    BAD,
    COLD,
    FULL,
    MARK,
    PALE,
    figure,
    math,
    np,
    page,
    say,
    tint,
)

ANGLE, A, B = math.radians(18), np.array((0.78, 0.0)), np.array((0.27, 0.62))
MIDDLE = np.array((6.75, 3.0))
TURN = np.array(((math.cos(ANGLE), -math.sin(ANGLE)), (math.sin(ANGLE), math.cos(ANGLE))))
BOX = (3.2, 10.3, 0.65, 5.35)


def atoms():
    """Above the shared row the rows shift to the right, below it they are the mirror image."""
    out = []
    for j in range(-9, 10):
        for i in range(-14, 15):
            p = i * A + abs(j) * np.array((B[0], 0)) + j * np.array((0, B[1]))
            q = MIDDLE + TURN @ p
            if BOX[0] < q[0] < BOX[1] and BOX[2] < q[1] < BOX[3]:
                out.append(q)
    return out


@figure("m2-14-check-find-the-plane", size=(FULL, 2.4), kind="drawing",
        alt="A field of equal dots in rows that rise a little to the right. Four dashed lines with the letters K, L, M and N run through it. Along one of them the slanting columns of dots change their direction.")
def plane(c):
    page(c, FULL, 2.4)
    for p in atoms():
        c.circle(tuple(p), 0.1, color="ink", width=0.5, fill=tint(COLD, 0.25), layer=MARK)
    along, up = TURN @ np.array((1.0, 0)), TURN @ np.array((0, 1.0))
    for name, at, way in (("K", MIDDLE + 3 * B[1] * up, along), ("L", MIDDLE, along), ("M", MIDDLE - 2 * B[1] * up, along), ("N", MIDDLE + (0.3, 0), TURN @ (B / math.hypot(*B)))):
        ends = []
        for s in (-1, 1):
            k = 0.0
            while BOX[0] - 0.35 < (at + s * k * way)[0] < BOX[1] + 0.35 and 0.3 < (at + s * k * way)[1] < 5.7:
                k += 0.02
            ends.append(tuple(at + s * k * way))
        c.segment(*ends, color=BAD if name in "KLM" else PALE, width=1.2, dash="dashed")
        say(c, ends[1][0] + 0.25, ends[1][1] + 0.05, name)
