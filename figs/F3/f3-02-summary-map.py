"""F3, Chapter 2, fig:usi-summary-map. The nitrate of the Mississippi in six units, and what each arrow has to know."""

from _f3_02 import AS_N, GOOD, MG, MMOL, POINT, lock, tint

from chb.figlib import FULL, figure

IONS = MMOL["NO3"] / 1000 * 6.02214076e23
assert f"{MG['NO3']} {MG['NO3'] / 1000:.4f} {MG['NO3'] / AS_N:.2f} {MMOL['NO3']:.3f} {IONS:.1e}" == "2.4 0.0024 0.54 0.039 2.3e+19"
W, H = 5.0, 1.7                                          # one box


@figure("f3-02-summary-map", size=(FULL, 2.9), kind="story",
        alt="A box in the middle left says 2.4 mg/L of nitrate. Five more boxes hang on it by arrows. With a lock, exact: 0.0024 g/L, and from 0.039 mmol/L "
            "to 2.3 times ten to the 19 ions in a litre. Without a lock: 2.4 ppm by mass needs the density of the water, 0.54 mg/L of nitrogen needs the "
            "formula of the ion, 0.039 mmol/L needs the molar mass, and 0.039 meq/L needs the charge.")
def summary_map(c):
    def box(x, y, one, two, colour=GOOD):
        c.rounded_rect(x, y, x + W, y + H, 0.2, color=colour, width=1.0, fill=tint(colour, 0.88))
        c.text((x + W / 2, y + 1.15), one, pos="center", color=colour)
        c.text((x + W / 2, y + 0.45), two, pos="center", size="footnotesize")

    def way(a, b, words, exact, at, pos="center"):
        c.arrow(a, b, color=GOOD if exact else POINT, width=1.2)
        c.text(at, words, pos=pos, gap=0, size="footnotesize", color=GOOD if exact else POINT)

    box(0, 0, "2.4 mg/L", "of nitrate", "#3a3a3a")
    box(0, 4.2, "2.4 ppm", "by mass")
    box(0, -4.2, "0.0024 g/L", "of nitrate")
    box(9.6, 4.2, "0.54 mg/L", "of nitrogen")
    box(9.6, 0, "0.039 mmol/L", "of ions")
    box(19.2, 4.2, "0.039 meq/L", "of charge")
    lx, ly = 19.2, 0
    c.rounded_rect(lx, ly, lx + W, ly + H, 0.2, color=GOOD, width=1.0, fill=tint(GOOD, 0.88))
    c.label((lx + W / 2, ly + 1.15), r"2.3\times10^{19}", pos="center", color=GOOD)
    c.text((lx + W / 2, ly + 0.45), "ions in a litre", pos="center", size="footnotesize")
    way((1.5, H + 0.1), (1.5, 4.1), "density of the water", False, (1.9, 2.95), "right")
    way((1.5, -0.1), (1.5, 1.8 - 4.2), "1000 mg for 1 g", True, (2.6, -1.25), "right")
    lock(c, 2.15, -1.25, GOOD, 0.9)
    way((W + 0.1, 1.5), (9.5, 4.6), "formula of the ion", False, (7.75, 2.6), "right")
    way((W + 0.1, 0.7), (9.5, 0.7), "molar mass", False, (7.3, 0.25))
    way((14.7, 1.5), (19.1, 4.6), "charge of the ion", False, (17.35, 2.6), "right")
    way((14.7, 0.7), (19.1, 0.7), "Avogadro", True, (16.9, 0.25))
    lock(c, 16.9, 1.15, GOOD, 0.9)
    lock(c, 9.9, -3.0, GOOD, 0.9)
    c.text((10.4, -3.0), "exact, the same for everything", pos="right", gap=0, color=GOOD)
    c.text((10.4, -3.8), "belongs to this ion or to this water", pos="right", gap=0, color=POINT)
    c.arrow((9.3, -3.8), (10.2, -3.8), color=POINT, width=1.2)
