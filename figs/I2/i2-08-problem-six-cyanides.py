"""I2, Chapter 8, fig:mlo-problem-cyanides. Distances from the metal to carbon in six cyanide complexes."""

from _i2_08 import INSIDE, page
from chb.figlib import FULL, figure

ROWS = ((r"\mathrm{[Cr(CN)_6]^{3-}}", 203.8, 209.9, "3"), (r"\mathrm{[Fe(CN)_6]^{3-}}", 192.9, 194.4, "5"), (r"\mathrm{[Fe(CN)_6]^{4-}}", 191.6, 194.2, "6"), (r"\text{Prussian blue, Fe with C}", 191.8, 192.3, "6"),
        (r"\mathrm{[Co(CN)_6]^{3-}}", 189.6, 191.0, "6"), (r"\mathrm{[Ni(CN)_4]^{2-}}", 185.9, 186.1, "8"))


@figure("i2-08-problem-six-cyanides", size=(FULL, 2.65), aspect="auto", kind="graph",
        alt="Six rows with the range of the distance from metal to carbon in pm and the number of d electrons. Chromium(III) 203.8 to 209.9, 3 electrons. Iron(III) 192.9 to 194.4, 5. Iron(II) 191.6 to 194.2, 6. Prussian blue 191.8 to 192.3, 6. "
            "Cobalt(III) 189.6 to 191.0, 6. Nickel(II) with four cyanide 185.9 to 186.1, 8.")
def problem_six_cyanides(c):
    page(c, FULL, 2.65)
    x = lambda v: 5.5 + (v - 185) * 0.265
    for v in range(185, 211, 5):
        c.segment((x(v), 0.95), (x(v), 6.15), color="light", width=0.8)
        c.text((x(v), 0.62), rf"\strut {v}", gap=0, color="muted")
    c.text((x(197.5), 0.2), r"\strut metal to carbon, pm", gap=0, color="muted")
    c.text((13.0, 6.4), r"\strut d electrons", pos="left", gap=0, color="muted")
    for k, (name, a, b, n) in enumerate(ROWS):
        y = 5.75 - 0.87 * k
        c.label((5.0, y), name, pos="left", gap=0)
        c.segment((x(a), y), (x(b), y), color=INSIDE, width=5.0)
        for v in (a, b):
            c.circle((x(v), y), 0.12, fill=INSIDE, color=INSIDE)
        c.text((12.75, y), n, gap=0)
