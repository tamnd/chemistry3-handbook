"""M3, Chapter 1, Section 3. The strength of steel 4130 in three sources."""

# names
from _m3 import METAL, dot, line, page, plot, says, words

from chb.figlib import FULL, figure
# end

H = 2.3


@figure("m3-01-one-steel-two-strengths", size=(FULL, H), kind="graph", aspect="auto",
        alt="Three rows of dots over an axis of tensile strength from 400 to 1500 megapascals. Two bars of a class of 2025 at 452 and 486, a sheet of 1951 at 807 and 827, one melt of 1963 at 896 for the soft and 1427 for the hard bars.")
def draw(c):
    page(c, FULL, H)
    at = plot(c, (4.4, 1.55, 12.9, 5.25), (300, 1500), (0, 3), (400, 600, 800, 1000, 1200, 1400), (), "tensile strength in MPa", "", grid=True)
    for k, (year, what, values) in enumerate((("class of 2025", "history not written down", ((452, "452"), (486, "486"))), ("report of 1951", "one sheet, two directions", ((807, "807"), (827, "827"))),
                                              ("report of 1963", "one melt, two treatments", ((896, "soft 896"), (1427, "hard 1427"))))):
        y = at(300, 2.5 - k)[1]
        words(c, 4.2, y, [rf"\textbf{{{year}}}", what], pos="left", gap=0, line=0.38)
        c.segment((4.4, y - 0.62), (12.9, y - 0.62), color="light", width=0.6)
        c.segment(at(values[0][0], 2.5 - k), at(values[1][0], 2.5 - k), color=METAL, width=1.2)
        for i, (v, w) in enumerate(values):
            x = at(v, 0)[0]
            dot(c, x, y, colour=METAL, r=0.11)
            words(c, x + (0.12 if i else -0.12), y + (0.0 if k < 2 else 0.33), w, pos=("right" if i else "left") if k < 2 else "center", gap=1.5)
    says(c, 13.35, 0.2, "measured, the dots of 1963 are means of three bars")
