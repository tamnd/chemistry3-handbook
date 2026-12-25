"""O3, Chapter 4, fig:sup-two-scales. Phenoxide and its place on the rulers of water and DMSO. Still picture of interactive/two-scales-slider."""

from _o3_04 import DMSO, RICH, WATER, molecules, page, pka, put, ruler, words

from chb.figlib import FULL, figure

H = 2.4


@figure("o3-04-two-scales-slider", size=(FULL, H), kind="structure",
        alt="On the left the anion of phenol. On the right two level rulers from 0 to 32. Phenol stands at 10.0 on the ruler of water and at 18.0 on the ruler of DMSO, and a "
            "slanted line joins the two points.")
def two(c):
    page(c, FULL, H)
    mol = molecules.structure("structures/phenoxide.yaml")
    put(c, lambda cc, p: molecules.skeletal(cc, mol, p, bond=0.95), 0.4, 3.6)
    words(c, 1.75, 1.3, "phenoxide")
    words(c, 1.75, 0.8, "from phenol", "mutedtext")
    up = ruler(c, 5.2, 13.1, 4.6, 0, 32, 4, name="", numbers=False, colour=WATER)
    low = ruler(c, 5.2, 13.1, 1.7, 0, 32, 4, name="", colour=DMSO)
    for v in range(0, 33, 4):
        c.segment((up(v), 4.6), (up(v), 4.72), color=WATER, width=0.8)
        words(c, up(v), 4.98, f"${v}$", "mutedtext")
    a, b = pka("phenol"), pka("phenol", "dmso")
    words(c, 5.2, 5.6, r"in water, $\mathrm{p}K_\mathrm{a}$", WATER, "right")
    words(c, 5.2, 0.8, r"in DMSO, $\mathrm{p}K_\mathrm{a}$(DMSO)", DMSO, "right")
    c.segment((up(a), 4.6), (low(b), 1.7), color=RICH, width=1.8)
    c.circle((up(a), 4.6), 0.11, fill=WATER, color=WATER, width=0.6)
    c.circle((low(b), 1.7), 0.11, fill=DMSO, color=DMSO, width=0.6)
    words(c, up(a) - 0.15, 4.2, f"{a:.1f}", WATER, "left")
    words(c, low(b) + 0.15, 2.1, f"{b:.1f}", DMSO, "right")
    words(c, (up(a) + low(b)) / 2 + 0.25, 3.25, f"loss: {b - a:.1f} units", RICH, "right")
