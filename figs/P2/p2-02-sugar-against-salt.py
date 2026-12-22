"""P2, Chapter 2, fig:sol-sugar-against-salt. The same number of formula units: salt gives two particles, sugar one."""

from _p2_02 import anion, cation, places, sugar, view_box, water

from chb.figlib import FULL, figure

UNITS = 6


@figure("p2-02-sugar-against-salt", size=(FULL, 2.35), panels=2, kind="particles",
        alt="Two boxes of water. Left: six sodium ions and six chloride ions, all apart. Right: six sugar molecules, "
            "each whole. The left box has twelve dissolved particles and the right box has six.")
def sugar_against_salt(a, b):
    for c in (a, b):
        view_box(c, 0, 0, 11, 6.4)
        c.view(-0.1, 11.1, -1.9, 7.4)
    spots = places(0.1, 0.1, 10.9, 6.3, [0.42] * UNITS + [0.6] * UNITS + [0.42] * 24, seed=12, gap=0.12)
    for k, p in enumerate(spots[2 * UNITS:]):
        water(a, p, 0.24, 77 * k)
    for p in spots[:UNITS]:
        cation(a, p, 0.42)
    for p in spots[UNITS:2 * UNITS]:
        anion(a, p, 0.6)
    spots = places(0.1, 0.1, 10.9, 6.3, [1.02] * UNITS + [0.42] * 22, seed=5, gap=0.1)
    for k, p in enumerate(spots[UNITS:]):
        water(b, p, 0.24, 77 * k)
    for k, p in enumerate(spots[:UNITS]):
        sugar(b, p, 0.85, 63 * k)
    a.text((5.5, 7.0), "6 units of salt")
    a.text((5.5, -0.65), "12 particles")
    b.text((5.5, 7.0), "6 molecules of sugar")
    b.text((5.5, -0.65), "6 particles")
    b.text((5.5, -1.55), "not to scale", color="muted")
