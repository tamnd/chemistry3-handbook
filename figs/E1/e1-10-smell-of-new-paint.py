"""E1, Chapter 10, fig:glu-smell-of-new-paint. Formaldehyde in the air of a test chamber in the two weeks after painting."""

from _e1_10 import GLUE_EDGE, frame, page, words

from chb.figlib import FULL, figure

# hours after painting, mg of formaldehyde in one cubic metre: fortmann1999, Table 5-12
DATA = [(0.41, 2.95), (0.93, 2.16), (2.74, 1.15), (4.29, 0.889), (5.10, 0.786), (7.42, 0.602), (11.69, 0.453), (22.66, 0.266), (28.99, 0.241), (47.77, 0.172),
        (120.42, 0.0596), (172.45, 0.0392), (342.69, 0.0151)]


@figure("e1-10-smell-of-new-paint", size=(FULL, 2.6), kind="graph",
        alt="Thirteen measured points joined by a line, over fifteen days. The first one, after 25 minutes, is at 2.95 mg in one cubic metre. The points fall steeply in the first day, "
            "to 0.27 after 23 hours, and then slowly, to 0.015 after two weeks, where the line cannot be told from zero.")
def smell(c):
    page(c, FULL, 2.6)
    at = frame(c, 1.6, 1.15, 11.2, 4.5, range(0, 16, 3), range(0, 4), "days after painting", "mg in one cubic metre of air")
    pts = [at(h / 24, v) for h, v in DATA]
    c.path(pts, color=GLUE_EDGE, width=1.4)
    for p in pts:
        c.point(p, color=GLUE_EDGE)
    for k, lines, to in ((0, ["2.95 after", "25 minutes"], (1.5, 2.45)), (7, ["0.27 after", "23 hours"], (2.6, 1.35)), (12, ["0.015 after", "two weeks"], (10.7, 0.52))):
        q = at(*to)
        c.segment(pts[k], (q[0] - 0.05 if k < 12 else q[0] + 2.0, q[1]), color="muted", width=0.7)
        words(c, q[0], q[1], lines, pos="right")
