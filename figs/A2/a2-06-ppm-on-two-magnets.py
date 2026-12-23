"""A2, Chapter 6, fig:cnm-two-magnets. The lines of 1,4-dimethylbenzene (record 834 of the BMRB: 134.70, 128.92 and 20.98 ppm) at 100.6 and
125.7 MHz, in hertz from the reference and in ppm."""

from _a2 import CARBON, page
from _a2_06 import PARA, words
from _a2_spectra import Sheet

from chb.figlib import FULL, figure

H = 3.25
MAGNETS = ((100.6, "9.40 T"), (125.7, "11.7 T"))
assert [round(5.78 * m) for m, _ in MAGNETS] == [581, 727]


@figure("a2-06-ppm-on-two-magnets", size=(FULL, H), aspect="auto", kind="graph",
        alt="Three lines on two magnets. In kilohertz from the reference they stand at 13.55, 12.97 and 2.11 for 9.40 tesla and at 16.93, 16.21 and 2.64 for 11.7 tesla, so all lines move to the left. In ppm "
            "both magnets give 134.70, 128.92 and 20.98, one exactly above the other.")
def two_magnets(c):
    page(c, FULL, H)
    x0, x1 = 2.1, 13.1
    for top, left, ticks, axis, scale in ((7.95, 18, (15, 10, 5, 0), "distance from the reference in kHz", True),
                                          (3.65, 160, (150, 100, 50, 0), "shift in ppm", False)):
        ends = []
        for k, (mhz, field) in enumerate(MAGNETS):
            y0 = top - 0.85 - 1.2 * k
            s = Sheet(c, (x0, x1, y0, y0 + 0.85), left, 0, "carbon", ticks if k else (), axis if k else "", CARBON, mark=False)
            at = [v * (mhz / 1000 if scale else 1) for v in PARA]
            for v in at:
                s.bar(v, 1.0, width=1.8)
            ends.append([(s.x(v), y0, y0 + 0.85) for v in at])
            words(c, 0.1, y0 + 0.6, field, pos="right", gap=0)
            words(c, 0.1, y0 + 0.2, f"{mhz} MHz", "mutedtext", pos="right", gap=0)
        for (a, low, _), (b, _, high) in zip(*ends, strict=True):
            c.segment((a, low - 0.04), (b, high + 0.04), color="muted", width=0.5, dash="dashed")
