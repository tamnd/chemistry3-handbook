"""I2, Chapter 4, fig:cfs-summary. Octahedron, tetrahedron and square on one scale."""

from _i2_04 import (
    AIMS,
    BETWEEN,
    CUBE,
    FOUR,
    GREY,
    RING,
    SIX,
    charge,
    d,
    energies,
    page,
    seen,
    stair,
)
from chb.figlib import FULL, figure


@figure("i2-04-summary-three-fields", size=(FULL, 3.5), aspect="auto", kind="energy-profile",
        alt="Three columns on one scale, with a small drawing of the charges under each. Octahedron: two levels above, three below. Tetrahedron: three "
            "above and two below, closer together. Square: x squared minus y squared alone on top, then xy, then xz and yz, then z squared.")
def summary_three_fields(c):
    page(c, FULL, 3.5)
    y, k = 5.0, 1.65
    c.segment((0.6, y), (13.0, y), color="muted", width=0.8, dash="dashed")
    six, four, flat = energies(SIX), energies(FOUR), energies(RING)
    assert len(CUBE) == 8
    stair(c, 2.3, y, k, [(six["z2"], 2, AIMS, r"$+0.60$"), (six["xy"], 3, BETWEEN, r"$-0.40$")])
    stair(c, 6.6, y, k, [(four["xy"], 3, AIMS, r"$+0.18$"), (four["z2"], 2, BETWEEN, r"$-0.27$")])
    stair(c, 10.7, y, k, [(flat["x2-y2"], 1, AIMS, d("x2-y2")), (flat["xy"], 1, BETWEEN, d("xy")), (flat["xz"], 2, BETWEEN, d("xz") + ", " + d("yz")),
                          (flat["z2"], 1, AIMS, d("z2"))])
    for x, charges, words in ((2.3, SIX, "octahedron"), (6.6, FOUR, "tetrahedron"), (10.7, RING, "square")):
        o = (x, 1.7)
        for p in sorted(charges, key=lambda q: seen(q, 28, 20)[2]):
            u, v, _ = seen(p, 28, 20)
            at = (o[0] + 0.85 * u, o[1] + 0.85 * v)
            c.segment(o, at, color="light", width=0.9)
            charge(c, at, 0.15)
        c.circle(o, 0.09, fill=GREY)
        c.text((x, 0.35), r"\strut " + words, gap=0)
