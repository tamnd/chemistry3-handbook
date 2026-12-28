"""P8, Chapter 9: energy on the way from a disc to a bag, for three sizes of the disc."""

from _p8_09 import EDGE, FULL, HEAD, R1, SEAT, curve, figure, page, plot, says, way, words

SIZES = ((0.6 * R1, HEAD, "dashed"), (1.3 * R1, SEAT, "solid"), (2.2 * R1, EDGE, "solid"))
assert way(SIZES[0][0], 0) < way(SIZES[0][0], 1) < way(SIZES[1][0], 0) < way(SIZES[2][0], 0)
assert max(way(SIZES[1][0], i / 200) for i in range(201)) > way(SIZES[1][0], 0) + 10
assert max(way(SIZES[2][0], i / 200) for i in range(201)) == way(SIZES[2][0], 0)


@figure("p8-09-edge-or-bend", size=(FULL, 3.0), kind="graph",
        alt="Energy in units of kT against the way from the flat disc to the closed bag. A disc with a radius of 5 nanometres begins low and climbs to 503. "
            "One with 11 nanometres begins at 653, goes over a hill and ends at 503. One with 18 nanometres begins at 1106 and goes "
            "downhill all the way to 503.")
def edge(c):
    page(c, FULL, 3.0)
    at = plot(c, (1.35, 1.4, 9.6, 6.5), (0, 1), (0, 1200), (0, 1), (0, 250, 500, 750, 1000), "", "energy, $k_\\mathrm{B}T$", grid=True, tick=lambda v: "flat disc" if v == 0 else "closed bag")
    for r, ink, dash in SIZES:
        curve(c, at, lambda x, r=r: way(r, x), 0, 1, ink, 2.2, dash=dash, n=200)
    for r, ink, _ in SIZES:
        c.circle(at(0, way(r, 0)), 0.09, color=ink, width=1.2, fill="white")
    c.circle(at(1, way(R1, 1)), 0.12, color="ink", width=1.4, fill="white")
    x = 9.95
    words(c, x, at(0, way(R1, 1))[1], ["each bag:", f"{way(R1, 1):.0f}, as large", "as it may be"], pos="right")
    for (r, ink, _), y, t in zip(SIZES, (2.05, 5.15, 6.2), ("stays a disc", "a hill, then a bag", "downhill to a bag"), strict=True):
        words(c, x, y, [f"$R = {r:.0f}$ nm:", t], pos="right", colour=ink)
    says(c, 13.2, 0.25, "computed, bending stiffness 20 $k_\\mathrm{B}T$, edge 40 pN")
