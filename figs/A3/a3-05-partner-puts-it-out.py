"""A3, Chapter 5, fig:glw-partner. Two excited molecules of quinine; one is hit by a chloride ion."""

from _a3_05 import DISTURB, FULL, GLOW, HEAT, MARK, SMALL, cos, molecule, page, photon, pi, sin, tint, words

from chb.figlib import figure


@figure("a3-05-partner-puts-it-out", size=(FULL, 3.2), kind="particles",
        alt="Two rows. In the upper row a violet photon goes into a molecule of two flat rings, the molecule is bright, and a "
            "blue photon goes out to the right. In the lower row a violet photon goes into a molecule, an orange ball marked "
            "Cl minus bumps into it, red lines for heat stand around the pale molecule, and no photon goes out. The ball "
            "flies on.")
def fig(c):
    page(c, FULL, 3.2)
    for y, name in ((6.0, "meets nobody"), (2.4, "meets a partner")):
        photon(c, (0.5, y), (2.3, y), wave=0.26)
        molecule(c, 3.2, y, 0.42, bright=True)
        c.arrow((4.35, y), (5.55, y), color="ink", width=1.2)
        words(c, 0.4, y + 1.35, name, pos="right")
    words(c, 4.95, 6.4, "19 ns")
    molecule(c, 7.0, 6.0, 0.42)
    photon(c, (8.0, 6.0), (10.0, 6.0), color=GLOW, wave=0.38)
    words(c, 10.3, 6.0, "light", pos="right", color=GLOW)
    molecule(c, 7.0, 2.4, 0.42)
    for a in (215, 245, 275, 305, 335):
        t = a * pi / 180
        x, y = 7.0 + 1.15 * cos(t), 2.4 + 0.9 * sin(t)
        c.path([(x + 0.09 * i * cos(t) + 0.06 * sin(2 * i) * sin(t), y + 0.09 * i * sin(t) - 0.06 * sin(2 * i) * cos(t)) for i in range(8)], color=HEAT, width=1.1)
    words(c, 8.9, 1.3, "heat, and no light", pos="right", color=HEAT)
    for x, y in ((7.55, 3.35), (10.4, 3.1)):
        c.circle((x, y), 0.32, n=40, color=DISTURB, width=1.2, fill=tint(DISTURB, 0.7), layer=MARK)
    c.text((7.55, 3.35), "$\\mathrm{Cl^-}$", gap=0, size=SMALL, color="ink")
    c.text((10.4, 3.1), "$\\mathrm{Cl^-}$", gap=0, size=SMALL, color="ink")
    c.arrow((8.0, 3.32), (9.95, 3.13), color=DISTURB, width=1.1)
    c.arrow((6.0, 4.5), (7.25, 3.65), color=DISTURB, width=1.1)
    words(c, 10.9, 3.1, "goes on", pos="right", color=DISTURB)
