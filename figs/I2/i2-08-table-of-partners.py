"""I2, Chapter 8, fig:mlo-partners. Which cloud of the metal finds which sum of ligand clouds, with the names of F7."""

from _i2_08 import AIMS, BETWEEN, FLAT, GREY, page, scene, sums
from chb.figlib import FULL, figure


@figure("i2-08-table-of-partners", size=(FULL, 3.55), aspect="auto", kind="drawing",
        alt="A table with pictures. Row 1: six plus clouds, partner s, name a 1 g, one pair. Row 2: a plus and a minus across, partner p, name t 1 u, three pairs. Row 3: signs plus, minus, plus, minus round "
            "the square, partner d x squared minus y squared and d z squared, name e g, two pairs. Row 4: nothing on the side of the ligands, d x y, d x z and d y z, name t 2 g, no pair with round clouds.")
def table_of_partners(c):
    page(c, FULL, 3.55)
    s = sums()
    xs = (2.0, 5.2, 8.6, 11.9)
    for x, words in zip(xs, ("six round clouds", "cloud of the metal", "which ones", "name, and pairs"), strict=True):
        c.text((x, 8.68), r"\strut " + words, gap=0, color="muted")
    rows = (("s", "s", GREY, r"$\mathrm{s}$", r"\mathrm{a_{1g}}", "1 pair"), ("px", "px", GREY, r"$\mathrm{p}_x$, $\mathrm{p}_y$, $\mathrm{p}_z$", r"\mathrm{t_{1u}}", "3 pairs"),
            ("x2-y2", "x2-y2", AIMS, r"$\mathrm{d}_{x^2-y^2}$, $\mathrm{d}_{z^2}$", r"\mathrm{e_g}", "2 pairs"), (None, "xy", BETWEEN, r"$\mathrm{d}_{xy}$, $\mathrm{d}_{xz}$, $\mathrm{d}_{yz}$", r"\mathrm{t_{2g}}", "nobody fits"))
    for k, (group, cloud, hue, words, name, pairs) in enumerate(rows):
        y = 7.3 - 2.08 * k
        c.segment((0.2, y + 1.06), (13.25, y + 1.06), color="light", width=0.9)
        if group:
            scene(c, (xs[0], y), 0.58, None, s[group], reach=1.3, r=0.22, metal=0.06, **FLAT)
        else:
            c.text((xs[0], y), r"\strut none", gap=0, color="muted")
        scene(c, (xs[1], y), 0.86, cloud, None, hue=hue, metal=0.05, **FLAT)
        c.text((xs[2], y), r"\strut " + words, gap=0, color=hue)
        c.label((xs[3] - 0.75, y), name, pos="center", gap=0, color=hue)
        c.text((xs[3] - 0.25, y), r"\strut " + pairs, pos="right", gap=0, color="ink" if group else "muted")
