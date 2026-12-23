"""A2, Chapter 12, fig:hnd-same. The ten carbon lines of (R)-carvone, measured, and the lines that the other hand must have."""

from _a2_12 import CARBON, FULL, OTHER, Sheet, carbon_lines, figure, it, page, words

LINES = carbon_lines()
assert len(LINES) == 10


@figure("a2-12-same-spectrum-twice", size=(FULL, 2.9), aspect="auto", kind="spectrum",
        alt="Two carbon spectra, one above the other, each with ten lines at 199.86, 146.69, 144.70, 135.40, 110.45, 43.13, 42.43, 31.21, 20.54 and 15.73 ppm. The upper "
            "one is R carvone, measured, with full lines. The lower one is S carvone, foretold, with broken lines at the same places.")
def twice(c):
    page(c, FULL, 2.9)
    top = Sheet(c, (0.3, 13.1, 4.55, 6.3), 210, 0, None, (), "", CARBON, mark=False)
    low = Sheet(c, (0.3, 13.1, 1.45, 3.2), 210, 0, None, (200, 150, 100, 50, 0), "shift of the carbon in ppm", CARBON, mark=False)
    for v in LINES:
        top.bar(v, 1.0, width=1.5)
        low.bar(v, 1.0, OTHER, width=1.5, dash="dashed")
    words(c, 6.75, 6.95, it("R", "carvone, measured"), CARBON)
    words(c, 6.75, 3.85, it("S", "carvone, foretold"), OTHER)
    names = {199.86: 0, 146.69: -0.42, 135.40: 0.42, 110.45: 0}
    for v in names:
        assert min(abs(v - q) for q in LINES) < 0.02
