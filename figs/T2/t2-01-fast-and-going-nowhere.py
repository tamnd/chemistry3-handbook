"""T2, Chapter 1, fig:stw-fast-and-going-nowhere. 400 flights with a mean of 0.127 µm in any direction, seen from one side."""

from _t2 import MOLECULES, SUGAR, words
from _t2_01 import MARK, math, page, random

from chb.figlib import FULL, figure

FREE = 0.127                                                       # µm, from the measured D and the mean speed (the text, section 4)


def flights(n, seed):
    rng, p, out, total = random.Random(seed), [0.0, 0.0, 0.0], [(0.0, 0.0, 0.0)], 0.0
    for _ in range(n):
        far, z, a = rng.expovariate(1 / FREE), rng.uniform(-1, 1), rng.uniform(0, 2 * math.pi)
        s = math.sqrt(1 - z * z)
        p = [p[0] + far * s * math.cos(a), p[1] + far * s * math.sin(a), p[2] + far * z]
        out.append(tuple(p))
        total += far
    return out, total


PATH, LONG = flights(400, 7)
END = math.dist(PATH[0], PATH[-1])


@figure("t2-01-fast-and-going-nowhere", size=(FULL, 3.0), kind="particles",
        alt="A tangled path of 400 short straight flights. The start and the end are marked, and they are a few micrometres apart, "
            "while the path is about 50 micrometres long.")
def views(c):
    page(c, FULL, 3.0)
    xs, ys = [p[0] for p in PATH], [p[1] for p in PATH]
    k = min(8.2 / (max(xs) - min(xs)), 6.4 / (max(ys) - min(ys)))
    at = lambda p: (4.7 + k * (p[0] - (max(xs) + min(xs)) / 2), 3.85 + k * (p[1] - (max(ys) + min(ys)) / 2))       # noqa: E731
    c.path([at(p) for p in PATH], color=MOLECULES, width=0.8)
    for p, name, ink in ((PATH[0], "start", "ink"), (PATH[-1], "end", SUGAR)):
        c.circle(at(p), 0.11, fill=ink, color=ink, width=0.6, layer=MARK)
    c.segment(at(PATH[0]), at(PATH[-1]), color=SUGAR, width=1.0, dash="dashed")
    c.segment((9.6, 0.8), (9.6 + k, 0.8), color="ink", width=1.6)
    words(c, 9.6 + k / 2, 1.2, "1 µm")
    c.circle((9.75, 6.6), 0.11, fill="ink", color="ink", width=0.6)
    words(c, 10.0, 6.6, "start", pos="right")
    c.circle((9.75, 6.05), 0.11, fill=SUGAR, color=SUGAR, width=0.6)
    words(c, 10.0, 6.05, "end", pos="right", colour=SUGAR)
    words(c, 9.6, 4.95, "400 flights", pos="right")
    words(c, 9.6, 4.35, f"path: {LONG:.0f} µm", pos="right", colour=MOLECULES)
    words(c, 9.6, 3.75, "from start to end:", pos="right")
    words(c, 9.6, 3.3, f"{END:.1f} µm", pos="right", colour=SUGAR)
    words(c, 9.6, 2.4, "simulated", pos="right", colour="mutedtext")
