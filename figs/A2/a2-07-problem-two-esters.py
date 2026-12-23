"""A2, Chapter 7, fig:shi-two-esters. The sheets of two esters C4H8O2, invented from the shifts of tables."""

from _a2_07 import AXIS, FULL, STRUT, WIDE, Signal, figure, page, proton

UPPER = (Signal(4.12, 2, ((7.1, 3),)), Signal(2.05, 3), Signal(1.26, 3, ((7.1, 2),)))
LOWER = (Signal(3.67, 3), Signal(2.32, 2, ((7.6, 3),)), Signal(1.15, 3, ((7.6, 2),)))


@figure("a2-07-problem-two-esters", size=(FULL, 3.2), aspect="auto", kind="spectrum",
        alt="Two proton spectra from 5 to 0.5 ppm. The upper sheet has signals at 4.12 for 2 H, 2.05 for 3 H and 1.26 for 3 H. The lower "
            "sheet has signals at 3.67 for 3 H, 2.32 for 2 H and 1.15 for 3 H.")
def esters(c):
    page(c, FULL, 3.2)
    for y0, signals, word, ticks, axis in ((4.9, UPPER, "sheet 1", (), ""), (1.1, LOWER, "sheet 2", (5, 4, 3, 2, 1), AXIS)):
        s = proton(c, (0.4, WIDE - 0.4, y0, y0 + 3.1), signals, 400, 5, 0.5, ticks, axis=axis, width=3, top=0.66, cut=0.5, mark=False)
        for q in signals:
            s.name(q.shift, 0.68, f"{q.shift:.2f}")
            s.name(q.shift, 0.84, f"{q.protons} H", colour="mutedtext")
        c.text((0.4, y0 + 2.85), STRUT + word, pos="right", gap=0)
