"""P5, Chapter 11, fig:pes-check-measured. Five sentences of an invented report."""

from _p5 import GREY, STRUT, page, says, tint

from chb.figlib import FULL, figure

LINES = ("The first electron of nitrogen costs 15.58 eV.",
         r"We saw the $\sigma$ orbital at 15.58 eV.",
         "The first two lines of the second band are 0.232 eV apart.",
         "In the second band the spring of the ion is softer than that of the molecule.",
         "Nitrogen has no deeper electrons than those of the third band.")


@figure("p5-11-check-what-was-measured", size=(FULL, 2.0), kind="drawing",
        alt="A sheet with five numbered sentences about nitrogen: the first electron costs 15.58 electronvolts; we saw the sigma orbital; two lines are 0.232 "
            "electronvolts apart; the spring of the ion is softer; there are no deeper electrons.")
def sheet(c):
    page(c, FULL, 2.0)
    c.rounded_rect(0.1, 0.1, 13.3, 4.95, 0.1, color=GREY, width=0.9, fill="white")
    c.text((0.4, 4.55), STRUT + r"\textbf{Report.} One spectrum, photons of 21.22 eV", pos="right", gap=0)
    says(c, 13.05, 4.55, "invented")
    for k, t in enumerate(LINES):
        y = 3.75 - 0.74 * k
        c.circle((0.7, y), 0.25, color=GREY, width=0.8, fill=tint(GREY, 0.85))
        c.text((0.7, y), str(k + 1), size="small")
        c.text((1.15, y), STRUT + t, pos="right", gap=0)
