"""S2, Chapter 8, fig:six-lab-fold-lines. Two lines for the scissors."""

from _s2 import Art, box, page
from _s2_08 import RED, paper, ray

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("s2-08-lab-fold-lines", size=(FULL, 3.45), kind="drawing",
        alt="Two pieces of folded paper, like thin pieces of cake. Each has a red line that starts on one long side, away from the point, and "
            "ends on the other long side at the round edge. On A the line is straight. On B it goes in steps, and no step turns back to the point.")
def lab_fold_lines(c):
    page(c, FULL, 3.45)
    a = Art(c)
    a.shape(box(0.05, 0.05, 13.41, 8.71, 0.3), "#FFF6E3", "#C9B99C", 1.0)
    for name, at, turn, line in (("A", (0.4, 0.45), 0, [(5.0, 0.0), (12.4, 30.0)]), ("B", (13.05, 8.3), 180, [(5.0, 0.0), (7.3, 5.0), (7.5, 12.5), (9.8, 16.0), (10.0, 23.5), (12.4, 30.0)])):
        w = Art(c, at, 1.0, turn)
        paper(w, 12.4, 0.0, 30.0)
        w.stroke([ray(r, t) for r, t in line], RED, 3.4, soft=False)
        c.text(w.T(ray(3.1, 14))[0], rf"\textbf{{{name}}}", size="LARGE")
