"""F3, Chapter 1, fig:val-one-length-three-scales. The thickness of one sheet against three scales: mm, micrometres, cm."""

from _f3_01 import MEAN, READ, SHEET_MM, tint

from chb.figlib import WIDE, figure

T = SHEET_MM[0]                                        # mm
ENDS = (f"{T:.4f}", f"{1000 * T:.1f}", f"{T / 10:.5f}")
assert ENDS == ("0.0775", "77.5", "0.00775")
SCALES = (("mm", 1, ("0", "0.02", "0.04", "0.06", "0.08")), ("µm", 1000, ("0", "20", "40", "60", "80")),
          ("cm", 0.1, ("0", "0.002", "0.004", "0.006", "0.008")))


@figure("f3-01-one-length-three-scales", size=(WIDE, 2.35), kind="drawing",
        alt="A bar for the thickness of one sheet, and under it three scales of the same length. On the first the bar ends at 0.0775 "
            "millimetres, on the second at 77.5 micrometres, on the third at 0.00775 centimetres.")
def one_length_three_scales(c):
    k = 10 / 0.08                                      # units of the drawing for one mm of thickness
    c.polygon([(0, 0), (T * k, 0), (T * k, 0.8), (0, 0.8)], width=0.9, fill=tint(READ, 0.6))
    c.text((T * k / 2, 0.4), "one sheet", pos="center")
    for i, (unit, factor, marks) in enumerate(SCALES):
        y = -0.7 - 1.35 * i
        c.segment((0, y), (10.3, y), width=0.9)
        for j, words in enumerate(marks):
            assert abs(float(words) - 0.02 * j * factor) < 1e-9
            c.segment((2.5 * j, y), (2.5 * j, y - 0.18), width=0.7)
            c.label((2.5 * j, y - 0.5), words, pos="center", size="footnotesize")
        c.segment((T * k, y + 0.6), (T * k, y - 0.12), color=MEAN, width=1.1)
        c.text((10.7, y), ENDS[i] + " " + unit, pos="right", gap=0, color=MEAN)
