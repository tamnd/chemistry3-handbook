"""O3, Chapter 5, fig:hid-trap-for-a-cation. A bromide opens; then the solvent and the trap race for the cation."""

from _o3 import GREY, IN, MODELS, OUT, STRUT, tint
from _o3_05 import cation, closed, disc, leaver, page

from chb.figlib import FULL, figure


@figure("o3-05-trap-for-a-cation", size=(FULL, 2.3), kind="particles",
        alt="Top row: the bromide R-Br opens and gives a cation and a bromide ion. Bottom row: one cation meets the solvent and becomes the product, and another cation meets a chloride ion and becomes R-Cl.")
def views(c):
    page(c, FULL, 2.3)
    c.rounded_rect(0.2, 3.1, 13.26, 5.0, 0.12, color=GREY, width=0.8)
    c.text((0.45, 5.35), STRUT + "the climb, once", pos="right", gap=0)
    closed(c, 3.1, 4.05, r"$\mathrm{Br}$", MODELS["C"], 0.42)
    c.arrow((4.6, 4.05), (6.4, 4.05), color="ink", width=1.4)
    c.text((5.5, 4.4), "$k_1$")
    cation(c, 7.6, 4.05, 0.42)
    leaver(c, 9.6, 4.05, r"$\mathrm{Br}^{-}$", MODELS["C"], 0.42)
    c.text((8.6, 4.05), "$+$")
    c.text((0.45, 2.72), STRUT + "the race, after it", pos="right", gap=0)
    for x0, partner, word, end in ((0.2, "solvent", "with the solvent", "product"), (6.85, "trap", "with the trap", "trap")):
        c.rounded_rect(x0, 0.35, x0 + 6.4, 2.35, 0.12, color=GREY, width=0.8)
        cation(c, x0 + 0.75, 1.5, 0.42)
        if partner == "solvent":
            c.circle((x0 + 1.75, 1.5), 0.17, fill=tint(GREY, 0.75), color=GREY, width=0.8)
        else:
            leaver(c, x0 + 1.95, 1.5, r=0.42)
        c.arrow((x0 + 2.6, 1.5), (x0 + 3.9, 1.5), color=IN if partner == "solvent" else OUT, width=1.4)
        if end == "product":
            c.segment((x0 + 4.7, 1.5), (x0 + 5.4, 1.5), color="ink", width=1.6)
            disc(c, x0 + 4.5, 1.5, r"$\mathrm{R}$", GREY, 0.42)
            c.circle((x0 + 5.35, 1.5), 0.17, fill=tint(GREY, 0.75), color=GREY, width=0.8)
        else:
            closed(c, x0 + 5.05, 1.5, r=0.42)
        c.text((x0 + 3.2, 0.68), STRUT + word, color=IN if partner == "solvent" else OUT)
