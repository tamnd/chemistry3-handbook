"""S2, Chapter 8, fig:six-problem-fold-and-cut. Which paper comes out of the cut?"""

from _s2 import CM, Art, box, page
from _s2_08 import paper, ray

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("s2-08-problem-fold-and-cut", size=(FULL, 3.5), kind="drawing",
        alt="At the top a thin folded paper, like a piece of cake, with a small corner cut out of one long side. Under it three round papers "
            "with holes. A has three holes, B has six and C has four.")
def problem_fold_and_cut(c):
    page(c, FULL, 3.5)
    a, h = Art(c), CM * 3.5 - 0.05
    a.shape(box(2.9, 5.2, 10.56, h, 0.3), "#FFF6E3", "#C9B99C", 1.0)
    w = Art(c, (4.0, 5.65), 1.0)
    paper(w, 5.6, 0, 28, layers=3)
    w.shape([ray(3.2, 28.6), ray(3.75, 22.5), ray(4.3, 28.6)], "#FFF6E3", None)
    w.stroke([ray(3.2, 28), ray(3.75, 22.5), ray(4.3, 28)], "#7C8AA0", 1.4, soft=False)
    for k, n in enumerate((3, 6, 4)):
        x = 0.05 + 4.54 * k
        a.shape(box(x, 0.05, x + 4.28, 4.95, 0.25), "#FFF6E3", "#C9B99C", 1.0)
        c.text((x + 0.42, 4.5), rf"\textbf{{{'ABC'[k]}}}", size="LARGE")
        s = Art(c, (x + 2.14, 2.3), 1.0)
        paper(s, 2.0, 0, 360)
        for j in range(12):
            s.stroke([(0, 0), ray(2.0, 30 * j)], "#C5CFDC", 0.8)
        for j in range(n):
            t = 90 + 360 * j / n
            s.shape([ray(1.14, t), ray(1.34, t + 5.5 * 1.6), ray(1.54, t), ray(1.34, t - 5.5 * 1.6)], "#FFF6E3", "#7C8AA0", 1.3)
