"""M2, Chapter 14, fig:flp-problem-twin. Three pictures of atoms: a twin with a plane, a single crystal with a step, and two crystals that only touch."""

from _m2_14 import COLD, FULL, MARK, figure, math, np, page, say, tint

A, B = np.array((0.52, 0.0)), np.array((0.17, 0.45))


def dots(c, box, places):
    for p in places:
        if box[0] < p[0] < box[2] and box[1] < p[1] < box[3]:
            c.circle((float(p[0]), float(p[1])), 0.085, color="ink", width=0.5, fill=tint(COLD, 0.25), layer=MARK)


def turned(p, degrees, at):
    t = math.radians(degrees)
    q = p - at
    return at + np.array((q[0] * math.cos(t) - q[1] * math.sin(t), q[0] * math.sin(t) + q[1] * math.cos(t)))


R = range(-14, 15)


@figure("m2-14-problem-twin", size=(FULL, 2.4), kind="drawing",
        alt="Three fields of equal dots, P, Q and R. In P the columns of dots lean to one side below a middle row and to the other side above it, and the middle row belongs to both. In Q all "
            "columns lean to the same side, and the upper edge has a step. In R the upper part is turned by an odd angle and its rows do not meet those of the lower part.")
def twins(c):
    page(c, FULL, 2.4)
    low, high = 1.0, 5.0
    for name, x in (("P", 0.3), ("Q", 4.75), ("R", 9.2)):
        say(c, x + 2.0, 0.45, name)
        mid = np.array((x + 2.0, 3.0))
        if name == "P":
            dots(c, (x, low, x + 4.0, high), [mid + i * A + np.array((B[0] * abs(j), B[1] * j)) for i in R for j in R])
        elif name == "Q":
            all_ = [mid + i * A + j * B for i in R for j in R]
            dots(c, (x, low, x + 4.0, high), [p for p in all_ if p[1] < 3.6 or p[0] < x + 2.1 + 0.38 * (p[1] - 3.6)])
        else:
            lower = [mid + i * A + j * B for i in R for j in R if j <= 0]
            upper = [turned(mid + i * A + j * B, 23, mid) for i in R for j in R]
            dots(c, (x, low, x + 4.0, high), lower + [p for p in upper if p[1] > 3.36])
