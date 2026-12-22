"""F3, Chapter 12, fig:awt-problem-five-elements. Five elements without names: a crowd of atoms, two mass spectra and two entries of the table.
Aluminium, copper, manganese, lithium and rhodium. Values from elements.yaml and refs/nistisotopes2015.yaml."""

from _f3_12 import COPPER, LIGHT, MEAN, WEIGHT, tint

from chb.figlib import FULL, figure


def lines(c, x, peaks, ticks):
    """A small mass spectrum: the masses from ticks[0] to ticks[-1] on a line 3.5 wide."""
    a, b = ticks[0], ticks[-1]
    at = lambda m: x - 1.75 + 3.5 * (m - a) / (b - a)      # noqa: E731
    c.segment((x - 1.75, 0.6), (x + 1.75, 0.6), width=0.8)
    for t in ticks:
        c.tick((at(t), 0.6), (0, 1))
        c.text((at(t), 0.1), str(t), size="footnotesize")
    for m, h in peaks:
        c.segment((at(m), 0.6), (at(m), 0.6 + 2.6 * h), color=LIGHT, width=2.4)


@figure("f3-12-problem-five-elements", size=(FULL, 1.75), kind="three-views",
        alt="Five boxes. A: twelve equal discs, each with the mass 26.98 u. B: a mass spectrum with two lines, near 63 and 65. C: the entry "
            "54.938043 with an uncertainty of 0.000002. D: the interval from 6.938 to 6.997. E: a mass spectrum with a single line near 103.")
def five_elements(c):
    for i, name in enumerate("ABCDE"):
        x = 5.2 * i
        c.rounded_rect(x - 2.45, -0.4, x + 2.45, 3.7, 0.2, color="muted", width=0.6)
        c.text((x, 4.15), name)
    for k in range(12):
        c.circle((-1.5 + k % 4, 3.0 - (k // 4) * 0.95), 0.36, fill=tint(LIGHT, 0.55), color=LIGHT, width=0.8)
    c.text((0, 0.1), "26.98 u each", size="footnotesize")
    lines(c, 5.2, [(m, x) for m, x, _ in COPPER], (62, 64, 66))
    c.text((10.4, 2.0), WEIGHT["Mn"]["value"], color=MEAN)
    c.text((10.4, 1.2), "± " + WEIGHT["Mn"]["uncertainty"], color=MEAN)
    c.text((15.6, 1.6), "[{}, {}]".format(*WEIGHT["Li"]["interval"]), color=MEAN)
    lines(c, 20.8, [(102.9055, 1.0)], (102, 103, 104))
