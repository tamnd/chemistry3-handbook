"""P1, Chapter 4, fig:nuc-cl2-pattern. All pairs of two chlorine atoms as the areas of a square, and the lines of the
molecule in the mass spectrum."""

from _p1_04 import CL, NEG, lines_of, pattern

from chb.figlib import FULL, figure, tint
from chb.figlib import physics as pl

P = CL[35][1]
SHADE = {70: tint(NEG, 0.75), 72: tint(NEG, 0.4), 74: NEG}


@figure("p1-04-cl2-pattern", size=(FULL, 2.6), panels=2, share=False, aspect="auto", kind="spectrum",
        alt="Left: a square cut at 0.758 along both sides. The largest field, 35 with 35, has 57.5 percent of the area. Two "
            "equal fields, 35 with 37 and 37 with 35, have 18.3 percent each. The small field, 37 with 37, has 5.9 percent. "
            "Right: the mass spectrum of the molecule with lines of 57.5, 36.7 and 5.9 percent at 70, 72 and 74.")
def cl2_pattern(square, spectrum):
    square.caption = "all pairs of two atoms"
    square.view(-0.16, 1.1, -0.03, 1.14)
    cuts = ((0, P, 35), (P, 1, 37))
    for x0, x1, a in cuts:
        square.text(((x0 + x1) / 2, 1), str(a), pos="above", gap=3)
        square.text((0, (x0 + x1) / 2), str(a), pos="left", gap=4)
        for y0, y1, b in cuts:
            square.polygon([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], color="ink", width=0.6, fill=SHADE[a + b])
            square.text(((x0 + x1) / 2, (y0 + y1) / 2), f"{100 * (x1 - x0) * (y1 - y0):.1f}", pos="center",
                        color="white" if a + b == 74 else "ink")
    spectrum.caption = "mass number of the ion"
    pl.plot_frame(spectrum, 68.6, 75.4, 0, 70, x="", y="", xticks=(69, 70, 71, 72, 73, 74, 75), yticks=(0, 20, 40, 60))
    lines_of(spectrum, pattern([CL, CL]))
    spectrum.text((68.7, 71), "percent", pos="above right", gap=0)
