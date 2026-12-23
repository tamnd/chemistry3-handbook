"""A1, Chapter 1, fig:qst-lie. A page of a notebook with one small mistake in it."""

from statistics import mean, stdev

from _a1 import STRUT, page

from chb.figlib import FULL, figure

ASH = (1.31, 1.28, 1.30, 1.29, 1.31)
PORTION_MG, KS = 5, 6.0
assert round(mean(ASH), 3) == 1.298 and round(stdev(ASH), 3) == 0.013
assert round((KS / (PORTION_MG / 1000)) ** 0.5) == 35


@figure("a1-01-problem-lie-one", size=(FULL, 1.85), aspect="auto", kind="drawing",
        alt="A page of a notebook with holes at its edge. Ash in a breakfast cereal. The powder was mixed, and five portions of 5 milligrams were weighed, each one was "
            "burned in an oven. Ash in percent: 1.31, 1.28, 1.30, 1.29, 1.31. A remark: they agree well.")
def lie(c):
    page(c, FULL, 1.85)
    c.polygon([(1.9, 0.1), (11.6, 0.1), (11.6, 4.6), (1.9, 4.6)], fill="#FFFEF7", color="muted", width=0.9)
    for i in range(7):
        c.segment((2.8, 0.62 + 0.56 * i), (11.3, 0.62 + 0.56 * i), color="#D6E4F0", width=0.7)
        c.circle((2.25, 0.62 + 0.6 * i), 0.1, n=18, fill="white", color="muted", width=0.7)
    c.segment((2.65, 0.1), (2.65, 4.6), color="#F0B6B6", width=0.8)
    for k, t in enumerate(("\\textbf{Ash in a breakfast cereal}", "One bag was ground and mixed.", f"Five portions of {PORTION_MG} mg were weighed.",
                           "Each was burned to ash in the oven.", "Ash, \\%: \\quad " + " \\quad ".join(f"{a:.2f}" for a in ASH), "They agree well.")):
        c.text((2.85, 4.18 - 0.56 * k), STRUT + t, pos="right", color="ink" if k != 5 else "#1D4ED8")
