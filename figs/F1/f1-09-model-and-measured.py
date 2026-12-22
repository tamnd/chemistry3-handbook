"""F1, Chapter 9, fig:eig-model-measured. The model with one stiffness beside the two measured wavenumbers."""

from _f1_09 import ANTI, KEEP, OTHER, RATIO, SECOND, SYM

from chb.figlib import WIDE, figure

BOTH = round(RATIO * SYM)
assert BOTH == 2552 and round(100 * (BOTH - ANTI) / ANTI) == 9


@figure("f1-09-model-and-measured", size=(WIDE, 1.9), kind="graph",
        alt="Two rows over one axis of wavenumbers from 1000 to 2800. Measured: marks at 1,333 and 2,349. Model: marks at 1,333, where it "
            "was fitted, and at 2,552. A red arrow from 2,349 to 2,552 is marked 9 percent too high.")
def model_and_measured(c):
    def x(v):
        return (v - 1000) / 1800 * 9
    c.arrow((-0.2, 0), (9.5, 0), width=0.9)
    for v in range(1000, 2801, 300):
        c.tick((x(v), 0))
        c.text((x(v), 0), f"{v:,}", pos="below", tick=True, gap=3)
    c.text((4.5, -0.85), "wavenumber (cm⁻¹)", pos="center", gap=0)
    for y, words, marks in ((1.75, "measured", (SYM, ANTI)), (0.45, "model", (SYM, BOTH))):
        c.text((-0.35, y + 0.25), words, pos="left", gap=0)
        for v, colour in zip(marks, (KEEP, OTHER), strict=True):
            c.segment((x(v), y - 0.05), (x(v), y + 0.55), color=colour, width=2.8)
            c.text((x(v), y + 0.25), f"{v:,}", pos="left", gap=5, color=colour)
    c.arrow((x(ANTI), 1.45), (x(BOTH), 1.45), color=SECOND, width=1.5)
    c.text((x(BOTH), 1.45), r"9\,\% too high", pos="right", gap=4, color=SECOND)
    c.text((x(SYM), 1.33), "fitted here", pos="center", gap=0, color="muted")
    c.view(-2.0, 11.0, -1.1, 2.5)
