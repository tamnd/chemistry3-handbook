"""B3, Chapter 1, fig:tfp-labels-fade. The decay of two labels, computed from the half-lives 14.27 and 87.37 days. The moving figure is interactive/labels-fade."""

from _b3 import GREY, PHOSPHORUS, SULFUR, page
from _b3_01 import plot, words
from chb.figlib import FULL, figure

HALF = (("$^{32}$P", 14.27, PHOSPHORUS), ("$^{35}$S", 87.37, SULFUR))


@figure("b3-01-labels-fade", size=(FULL, 2.75), aspect="auto", kind="graph",
        alt="Two falling curves over 90 days that begin at 100. Phosphorus-32 is at 50 after 14 days and at 26 after 28 days. Sulfur-35 is at 80 after 28 days and at 50 after 87 days.")
def labels_fade(c):
    page(c, FULL, 2.75)
    at = plot(c, 1.3, 1.25, 11.6, 5.0, (0, 90), (0, 100), [0, 14, 28, 42, 56, 70, 84], [0, 25, 50, 75, 100], "days", "percent of the label that is left")
    c.segment(at(28, 0), at(28, 100), color=GREY, width=0.9, dash="dashed")
    for name, half, ink in HALF:
        c.path([at(k, 100 * 0.5 ** (k / half)) for k in range(91)], color=ink, width=2.0)
        v = 100 * 0.5 ** (28 / half)
        p = at(28, v)
        c.circle(p, 0.11, fill=ink, color="white", width=0.8)
        words(c, p[0] + 0.2, p[1] + 0.25, f"{v:.0f}", "right")
    words(c, at(60, 72)[0], at(60, 72)[1], "$^{35}$S, half-life 87.37 days".replace("$^{35}$", "\\textsuperscript{35}"), "right", "#8A5A00")
    words(c, at(44, 20)[0], at(44, 20)[1], "\\textsuperscript{32}P, half-life 14.27 days", "right", PHOSPHORUS)
