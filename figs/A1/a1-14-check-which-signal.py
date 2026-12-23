"""A1, Chapter 14, fig:qua-check-signals. Four charts and four stories in another order. The numbers are invented."""

from _a1_14 import Chart, card, lines, page, words

from chb.figlib import FULL, figure

CHARTS = {"A": (-0.6, 0.3, -0.4, 0.6, 0.1, 0.8, 1.2, 0.9, 1.7, 1.4, 2.2, 2.0), "B": (0.7, -0.5, 1.0, -1.2, -3.7, 0.4, -0.8, 0.9, 0.1, -0.6, 1.3, -0.2),
          "C": (0.5, -0.7, 0.8, -0.2, 0.6, -1.0, 0.3, -2.4, -1.6, -2.1, -1.3, -2.6), "D": (0.3, -0.4, 0.5, -0.1, -0.6, 2.4, -1.9, 2.7, -2.5, 1.5, -2.8, 2.2)}
STORIES = (("1.", "A new colleague fills the", "pipette, now a bit too high,", "now a bit too low."), ("2.", "The control sample dries out", "a little every day."),
           ("3.", "On one Thursday somebody", "took a pipette that was", "too small."), ("4.", "A new bottle of the standard", "was opened."))


@figure("a1-14-check-which-signal", size=(FULL, 3.4), aspect="auto", kind="graph",
        alt="Four charts, A to D. A rises slowly. B has one point below the lower limit. C falls by two standard deviations after day seven and stays there. D becomes wide after day five. Beside them four stories: a new "
            "colleague with an unsteady pipette, a control sample that dries out, a small pipette on one Thursday, a new bottle of the standard.")
def which(c):
    page(c, FULL, 3.4)
    for k, (name, values) in enumerate(CHARTS.items()):
        y = 6.55 - 2.13 * k
        Chart(c, (0.7, y, 7.2, y + 1.95), 12).points(values, r=0.08, mark=False)
        words(c, (0.3, y + 1.0), r"\textbf{" + name + "}")
    for k, (n, *rows) in enumerate(STORIES):
        y = 6.55 - 2.13 * k
        card(c, 7.6, y, 13.3, y + 1.95)
        words(c, (7.8, y + 1.45), n, pos="right")
        lines(c, 8.35, y + 1.45, rows, step=0.47, pos="right")
