"""F3, Chapter 7, fig:rep-summary-map. From four weighings to a report, in five steps."""

from _f3_07 import FOUR, GOOD, MEAN, RANGE, READ, SPREAD, M, U, tint

from chb.figlib import FULL, figure

assert f"{M:.7f}" == "2.3000775" and f"{U:.8f}" == "0.00090962"

STEPS = [("1  readings", READ, [f"{x:.5f}" for x in FOUR], "in g"),
         ("2  mean and u", SPREAD, ["2.3000775", "0.00090962"], "all digits"),
         ("3  which kind?", RANGE, ["one u, from", "4 fillings"], "say it"),
         ("4  round once", MEAN, ["2.3001", "0.0009"], "u decides"),
         ("5  report", GOOD, ["2.3001(9) g", "and one", "sentence"], "for a reader")]


@figure("f3-07-summary-map", size=(FULL, 2.0), kind="drawing",
        alt="Five boxes in a row, joined by arrows. 1, the four readings of Rayleigh. 2, the mean 2.3000775 and its standard uncertainty "
            "0.00090962 with all digits. 3, the kind of doubt: one standard uncertainty from four fillings. 4, rounding: 2.3001 and 0.0009. "
            "5, the report: 2.3001(9) grams and one sentence.")
def summary_map(c):
    w, gap, h = 4.0, 0.75, 3.5
    for i, (head, colour, lines, foot) in enumerate(STEPS):
        x = i * (w + gap)
        c.polygon([(x, 0), (x + w, 0), (x + w, h), (x, h)], fill=tint(colour, 0.88), color=colour, width=0.9)
        c.text((x + w / 2, h + 0.5), head, pos="center", color=colour)
        c.text((x + w / 2, -0.5), foot, pos="center", color="muted")
        for k, line in enumerate(lines):
            c.text((x + w / 2, h / 2 + 0.78 * ((len(lines) - 1) / 2 - k)), line, pos="center")
        if i:
            c.arrow((x - gap + 0.08, h / 2), (x - 0.08, h / 2), color="ink", width=1.0)
