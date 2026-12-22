"""F2, Chapter 2, fig:lbl-skull-against-mark. The classes of acute toxicity for swallowing, on a scale of dose."""

from math import log10

from _f2_ghs import pictogram
from _f2_label import tint

from chb.figlib import FULL, figure

COLOURS = "real"

# Table 3.1.1 of Annex I of Regulation (EC) No 1272/2008, oral, mg for each kg of the body
LIMITS = (50, 300, 2000)   # there is one more limit at 5, between category 1 and category 2; both say Fatal
WORDS = (("Fatal", "#7F1D1D"), ("Toxic", "#B45309"), ("Harmful", "#CA8A04"), ("no picture", "#6B7280"))


@figure("f2-02-skull-against-mark", size=(FULL, 1.9), kind="graph",
        alt="A line for the dose in milligrams for each kilogram of the body, on a scale of powers of ten from 1 to 10 000. Up to 50: "
            "Fatal if swallowed, with the skull. From 50 to 300: Toxic if swallowed, with the skull. From 300 to 2000: Harmful if swallowed, "
            "with the exclamation mark. Above 2000: no picture for this harm.")
def skull_mark(c):
    c.view(0, 13.4, -0.95, 3.8)

    def x(d):
        return 0.5 + 3.1 * log10(d)
    ends = [1, *LIMITS, 10000]
    for i, (word, colour) in enumerate(WORDS):
        x0, x1 = x(ends[i]), x(ends[i + 1])
        c.path([(x0, 0.35), (x1, 0.35), (x1, 1.0), (x0, 1.0)], closed=True, fill=tint(colour, 0.72), color="white", width=1.0)
        c.text(((x0 + x1) / 2, 0.68), word, size="normalsize", gap=0)
    c.arrow((x(1), 0.35), (x(10000) + 0.35, 0.35), width=1.0)
    for d in ends:
        c.segment((x(d), 0.35), (x(d), 0.22), width=0.9)
        c.text((x(d), -0.05), f"{d}" if d < 10000 else "10 000", gap=0)
    c.text((6.7, -0.6), "dose in milligrams for each kilogram of the body", gap=0)
    pictogram(c, (x(1) + x(300)) / 2, 2.4, 1.15, "GHS06")
    pictogram(c, (x(300) + x(2000)) / 2, 2.4, 1.15, "GHS07")
