"""I2, Chapter 5, fig:hue-metals. The gap of twelve ions with six water, the ions with 2+ and with 3+ in two groups."""

from _i2_05 import AIMS, digits, page, tint
from _i2_numbers import GAP
from chb.figlib import FULL, figure

TWO, THREE = ("V", "Cr", "Mn", "Fe", "Co", "Ni", "Cu"), ("Ti", "V", "Cr", "Mn", "Fe")
STRETCHED = {("Cr", 2), ("Cu", 2), ("Mn", 3)}
WARM = "#B45309"


@figure("i2-05-row-of-metals", size=(FULL, 2.7), aspect="auto", kind="graph",
        alt="Bars for the gap with six water. Ions with 2+: vanadium 12,600, chromium 13,900, manganese 8500, iron 10,400, cobalt 9300, nickel 8500, copper 12,400. Ions with 3+: "
            "titanium 20,300, vanadium 18,900, chromium 17,400, manganese 21,000, iron 14,300. Chromium 2+, copper 2+ and manganese 3+ are only outlined, because their octahedron "
            "is stretched.")
def row_of_metals(c):
    page(c, FULL, 2.7)
    y = lambda v: 1.35 + 4.6 * v / 21000
    c.segment((0.3, 1.35), (13.2, 1.35), width=1.0)
    for start, metals, charge, hue in ((0.75, TWO, 2, AIMS), (8.55, THREE, 3, WARM)):
        for k, metal in enumerate(metals):
            at, gap = start + 1.02 * k, GAP[f"[{metal}(H2O)6]{charge}+"][0]
            free = (metal, charge) in STRETCHED
            c.polygon([(at - 0.36, 1.35), (at + 0.36, 1.35), (at + 0.36, y(gap)), (at - 0.36, y(gap))], fill="white" if free else tint(hue, 0.55), color=hue, width=1.2,
                      **({"dash": "dashed"} if free else {}))
            c.text((at, y(gap) + 0.28), r"\strut " + digits(gap), gap=0, size="footnotesize")
            c.label((at, 0.95), rf"\mathrm{{{metal}^{{{charge}+}}}}", pos="center", gap=0)
    c.text((3.8, 0.35), r"\strut two charges, 8500 to 13,900", gap=0, color="muted")
    c.text((10.6, 0.35), r"\strut three charges, 14,300 to 21,000", gap=0, color="muted")
    c.text((0.3, 6.5), r"\strut gap with six water in cm$^{-1}$; broken line: a stretched octahedron", pos="right", gap=0, color="muted")
