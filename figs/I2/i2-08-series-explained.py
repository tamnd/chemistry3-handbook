"""I2, Chapter 8, fig:mlo-series. Ten ligands on chromium(III): what the bond along the line gives, and what the clouds beside it take or add."""

from _i2_04 import digits
from _i2_08 import AIMS, CM, KINDS, page, tint
from chb.figlib import FULL, figure

ROWS = (("I-", r"$\mathrm{I^-}$"), ("Br-", r"$\mathrm{Br^-}$"), ("Cl-", r"$\mathrm{Cl^-}$"), ("H2O", r"$\mathrm{H_2O}$"), ("F-", r"$\mathrm{F^-}$"), ("OH-", r"$\mathrm{OH^-}$"),
        ("py", "pyridine"), ("NH3", r"$\mathrm{NH_3}$"), ("en", "en"), ("CN-", r"$\mathrm{CN^-}$"))


@figure("i2-08-series-explained", size=(FULL, 3.45), aspect="auto", kind="graph",
        alt="Ten bars for chromium(III), from iodide at the bottom of the row to cyanide. The full length is three times e sigma. For iodide, bromide, chloride, water, fluoride and hydroxide a brown part at the end is taken away, for "
            "ammonia and en nothing, for pyridine and cyanide a green part is added. The gaps that remain: 9620, 12,340, 13,180, 15,250, 16,600, 17,200, 19,770, 21,540, 21,780 and 26,310.")
def series_explained(c):
    page(c, FULL, 3.45)
    x0, k = 2.35, 8.6 / 27000
    assert [3 * CM[a][0] - 4 * CM[a][1] for a, _ in ROWS] == sorted(3 * CM[a][0] - 4 * CM[a][1] for a, _ in ROWS)
    for v in range(0, 30000, 5000):
        c.segment((x0 + k * v, 1.05), (x0 + k * v, 8.0), color="light", width=0.8)
        c.text((x0 + k * v, 0.72), r"\strut " + digits(v), gap=0, color="muted")
    c.text((x0 + 4.3, 0.24), r"\strut cm$^{-1}$", gap=0, color="muted")

    def bar(a, b, y, hue, light, dash=None):
        c.polygon([(x0 + k * a, y - 0.21), (x0 + k * b, y - 0.21), (x0 + k * b, y + 0.21), (x0 + k * a, y + 0.21)], fill=tint(hue, light), color=hue, width=0.9)
    for i, (key, name) in enumerate(ROWS):
        y = 7.65 - 0.68 * i
        s, p = 3 * CM[key][0], 4 * CM[key][1]
        gap = s - p
        kind = "donor" if p > 0 else "acceptor" if p < 0 else "none"
        c.text((x0 - 0.15, y), r"\strut " + name, pos="left", gap=0, color=KINDS[kind])
        bar(0, min(s, gap), y, AIMS, 0.6)
        if p > 0:
            bar(gap, s, y, KINDS["donor"], 0.8)
            c.segment((x0 + k * gap + 0.08, y - 0.14), (x0 + k * s - 0.08, y + 0.14), color=KINDS["donor"], width=0.9)
        if p < 0:
            bar(s, gap, y, KINDS["acceptor"], 0.45)
        c.text((13.3, y), r"\strut " + digits(gap), pos="left", gap=0)
    c.text((13.3, 8.35), r"\strut gap", pos="left", gap=0, color="muted")
    c.text((x0, 8.35), r"\strut violet and brown: $3e_\sigma$; brown is taken away, green is added", pos="right", gap=0, color="muted")
