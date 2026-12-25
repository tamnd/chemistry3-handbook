"""O3, Chapter 4, fig:sup-look-equal. Three strong acids in water, with no whole molecule left."""

from _o3_04 import GREY, page, particles, words

from chb.figlib import FULL, figure

H = 2.5


@figure("o3-04-strong-acids-look-equal", size=(FULL, H), kind="particles",
        alt="Three equal boxes with the labels HCl, HBr and HI in water. Each box has five ions H3O+ and five anions: chloride, bromide or iodide. No box has a whole "
            "molecule of the acid. Under each box stands pH 2.00.")
def three(c):
    page(c, FULL, H)
    for k, (acid, ion) in enumerate((("HCl", "Cl-"), ("HBr", "Br-"), ("HI", "I-"))):
        x0 = 0.2 + 4.45 * k
        box = particles.box(c, x0, 1.75, x0 + 4.1, 5.45)
        particles.fill(c, box, {"H3O+": 5, ion: 5}, r=0.27, seed=4 + k, gap=0.16)
        words(c, x0 + 2.05, 5.95, f"$\\mathrm{{{acid}}}$ in water")
        words(c, x0 + 2.05, 1.35, "pH 2.00", GREY)
    particles.key(c, (0.9, 0.55), ("H3O+", "Cl-", "Br-", "I-"), r=0.27, step=2.3)
    words(c, 13.2, 0.55, "the water is not drawn", "mutedtext", "left")
