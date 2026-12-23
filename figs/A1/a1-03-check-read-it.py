"""A1, Chapter 3, fig:std-check-read. Four fields of the certificate of SRM 919b, for the check."""

from _a1_03 import STRUT, page, paper, tint

from chb.figlib import FULL, figure

LINES = ("mass fraction of sodium chloride: \\quad 99.835 \\% $\\pm$ 0.020 \\%", "The number after $\\pm$ holds the factor $k = 2$.",
         "Portions of 170 mg or more. Dried. Weighed in air of 60 \\% humidity or less.", "Valid until 1 March 2027.")


@figure("a1-03-check-read-it", size=(FULL, 1.95), aspect="auto", kind="drawing",
        alt="A paper with the title SRM 919b, sodium chloride. Its lines: 99.835 percent with 0.020 percent, the factor k is 2, portions of 170 mg or more, dried and weighed at 60 percent "
            "humidity or less, valid until 1 March 2027.")
def read(c):
    page(c, FULL, 1.95)
    paper(c, 0.6, 0.1, 12.2, 4.75, fold=0.45)
    c.text((0.95, 4.35), STRUT + "\\textbf{SRM 919b, sodium chloride}", pos="right")
    for k, t in enumerate(LINES):
        y = 3.45 - 0.9 * k
        c.polygon([(0.85, y - 0.32), (12.55, y - 0.32), (12.55, y + 0.32), (0.85, y + 0.32)], fill=tint("#1D4ED8", 0.92 if k % 2 else 0.85), color=None)
        c.text((1.0, y), STRUT + t, pos="right")
