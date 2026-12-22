"""F3, Chapter 2, fig:usi-three-views-one-litre. A litre of the Mississippi: the glass, a cube of 100 nm, and its nitrate in numbers."""

from random import Random

from _f3_02 import AS_N, GOOD, MG, MMOL, POINT, tint

from chb.figlib import FULL, figure
from chb.figlib import chem as ch

IONS = MMOL["NO3"] / 1000 * 6.022e23 * (1e-6) ** 3       # in a cube with an edge of 100 nm, which is 1e-6 dm
WATER = 55.3 * 6.022e23 * (1e-6) ** 3
assert round(IONS) == 23 and f"{WATER:.1e}" == "3.3e+07"


def places(n, seed, gap):
    """n points in the unit square with a smallest distance, at random with a fixed start."""
    rng, out = Random(seed), []
    while len(out) < n:
        p = (rng.random(), rng.random())
        if all((p[0] - q[0]) ** 2 + (p[1] - q[1]) ** 2 > gap**2 for q in out):
            out.append(p)
    return out


@figure("f3-02-three-views-one-litre", size=(FULL, 2.2), panels=3, cols=3, kind="three-views",
        alt="Three pictures. What you see: a jug with one litre of clear water. What the particles do: a cube with an edge of 100 nanometres "
            "and 23 nitrate ions in it. What the symbols say: 2.4 milligrams of nitrate, 0.54 milligrams of nitrogen and 0.039 millimoles.")
def three_views_one_litre(cs):
    see, inside, says = ch.three_views(*cs)
    see.polygon([(3.0, 1.6), (7.0, 1.6), (7.0, 6.3), (3.0, 6.3)], fill=tint(GOOD, 0.8), color=None)
    see.path([(3.0, 8.2), (3.0, 1.6), (7.0, 1.6), (7.0, 8.2)], width=1.1)
    see.segment((3.0, 6.3), (7.0, 6.3), color=GOOD, width=0.9)
    see.text((5.0, 4.0), "1 L", pos="center")
    x, y, s, d = 1.6, 1.7, 5.0, 1.4
    for a, b in (((x, y), (x + s, y)), ((x + s, y), (x + s, y + s)), ((x + s, y + s), (x, y + s)), ((x, y + s), (x, y)), ((x, y + s), (x + d, y + s + d)),
                 ((x + s, y + s), (x + s + d, y + s + d)), ((x + s, y), (x + s + d, y + d)), ((x + d, y + s + d), (x + s + d, y + s + d)),
                 ((x + s + d, y + d), (x + s + d, y + s + d))):
        inside.segment(a, b, width=0.8, color="muted")
    for k, (u, v) in enumerate(places(23, 4, 0.13)):
        t = (k * 0.37) % 1 * 0.8
        inside.point((x + 0.3 + (s - 0.6) * u + d * t, y + 0.3 + (s - 0.6) * v + d * t), color=POINT, r=1.7)
    inside.text((x + s / 2, 1.0), "edge 100 nm", pos="center")
    for k, words in enumerate((f"{MG['NO3']} mg of nitrate", f"{MG['NO3'] / AS_N:.2f} mg of nitrogen", f"{MMOL['NO3']:.3f} mmol", "0.039 meq")):
        says.text((5.0, 7.2 - 1.6 * k), words, pos="center", color=POINT if k == 0 else "ink")
