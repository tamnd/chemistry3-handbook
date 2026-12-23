"""O1, Chapter 3, fig:whe-which-counts. Three pairs of drawings, one for each question on their weight."""

from _o1_03 import RIGHT, heads, molecules, page, state, words

from chb.figlib import FULL, figure

COLOURS = "real"
ROWS = [("1  full counts?", molecules.mechanism("mechanisms/protonated-methanal-two-drawings.yaml"), (2, 1), "all counts are full", "carbon has only six"),
        ("2  few charges?", molecules.mechanism("mechanisms/methanamide-two-drawings.yaml"), (1, 2), "no charge", "two charges"),
        ("3  minus at the greedy atom?", molecules.mechanism("mechanisms/ethenolate-two-drawings.yaml"), (1, 2), "minus on oxygen", "minus on carbon")]


@figure("o1-03-which-drawing-counts", size=(FULL, 3.2), kind="structure",
        alt="Three rows with two drawings each and a sign with two heads between them. Row 1: H2C=OH with a plus on oxygen counts more than the drawing with a "
            "plus on carbon, which has only six electrons there. Row 2: methanamide without charges counts more than the drawing with C=N, a plus on "
            "nitrogen and a minus on oxygen. All atoms have full counts in both. Row 3: the ethenolate ion with the minus on oxygen counts more than the one with the minus on carbon.")
def counts(c):
    page(c, FULL, 3.2)
    words(c, 5.9, 7.8, "counts more", RIGHT)
    words(c, 10.8, 7.8, "counts less", "mutedtext")
    for k, (rule, record, (a, b), more, less) in enumerate(ROWS):
        y = 6.55 - 2.5 * k
        words(c, 0.2, y, rule, "ink", "right")
        for n, x, t in ((a, 5.9, more), (b, 10.8, less)):
            trial, _ = state(c.__class__(), record, n, 0, 0, arrows=False, letters="all")
            wide = trial.box[2] - trial.box[0]
            state(c, record, n, x - wide / 2, y + 0.1, arrows=False, letters="all")
            words(c, x, y - 1.1, t, "mutedtext")
        heads(c, 7.95, y, 0.8)
        if k:
            c.segment((0.2, y + 1.02), (13.0, y + 1.02), color="light", width=0.7)
