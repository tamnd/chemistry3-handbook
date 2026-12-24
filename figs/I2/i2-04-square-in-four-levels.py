"""I2, Chapter 4, fig:cfs-square. The four levels of a square, computed with charges and the cloud of nickel(II)."""

from _i2_04 import AIMS, BETWEEN, GREY, RING, SIX, T, cloud, d, energies, page, stair

from chb.figlib import FULL, figure


@figure("i2-04-square-in-four-levels", size=(FULL, 3.4), aspect="auto", kind="energy-profile",
        alt="Left the two shelves of the octahedron, plus 0.6 and minus 0.4. Right the four levels of a square: x squared minus y squared alone at the top "
            "at plus 2.0, xy at plus 1.0, then xz and yz together at minus 0.9, and z squared at minus 1.2. The distance between the two upper ones is the gap of the octahedron.")
def square_in_four_levels(c):
    page(c, FULL, 3.4)
    six, flat = energies(SIX), energies(RING)
    assert 2.4 < T < 2.7 and abs(flat["x2-y2"] - flat["xy"] - 1) < 1e-9
    y, k = 3.85, 1.95
    c.segment((1.6, y), (9.2, y), color="muted", width=0.8, dash="dashed")
    c.text((1.45, y), "mean", pos="left", gap=0, color="muted")
    stair(c, 3.5, y, k, [(six["z2"], 2, AIMS, ""), (six["xy"], 3, BETWEEN, "")])
    c.label((2.4, y + 0.6 * k), r"\mathrm{e_g}", pos="left", gap=0, color=AIMS)
    c.label((2.4, y - 0.4 * k), r"\mathrm{t_{2g}}", pos="left", gap=0, color=BETWEEN)
    for name, x, hue, n in (("x2-y2", 8.0, AIMS, 1), ("xy", 8.0, BETWEEN, 1), ("xz", 8.0, BETWEEN, 2), ("z2", 8.0, AIMS, 1)):
        h = y + k * flat[name]
        start = six[name]
        c.segment((4.5, y + k * start), (x - 0.65, h), color="light", width=0.9, dash="dashed")
        stair(c, x, y, k, [(flat[name], n, hue, (d("xz") + ", " + d("yz") if n == 2 else d(name)) + rf"\quad ${flat[name]:+.1f}$")])
    cloud(c, (12.3, y + k * 1.5 + 0.1), "x2-y2", 0.62, turn=-90, tilt=90, charges=RING, axes=0, r=0.13)
    cloud(c, (12.3, y - k * 1.0), "z2", 0.62, turn=28, tilt=20, charges=RING, axes=0, r=0.13)
    a, b = y + k * flat["xy"], y + k * flat["x2-y2"]
    c.arrow((7.1, (a + b) / 2), (7.1, b), width=0.9)
    c.arrow((7.1, (a + b) / 2), (7.1, a), width=0.9)
    c.label((6.95, (a + b) / 2), r"\Delta_\mathrm{o}", pos="left", gap=0)
    c.text((3.5, 0.4), r"\strut octahedron", gap=0)
    c.text((8.3, 0.4), r"\strut square", gap=0)
    c.text((0.3, 8.15), "energy, in gaps of the octahedron", pos="right", gap=0, color=GREY)
