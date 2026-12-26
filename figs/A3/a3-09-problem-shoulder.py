"""A3, Chapter 9, fig:clm-shoulder. A peak with something on its right flank."""

from _a3_09 import TRACE, model, np, page, peak, plot
from chb.figlib import FULL, figure

H = 3.0


@figure("a3-09-problem-shoulder", size=(FULL, H), kind="graph",
        alt="One peak between 4.5 and 5.8 minutes with its top at about 5.0 minutes. Its left flank is steep and smooth. Its right flank is less "
            "steep and bulges near 5.2 minutes.")
def draw(c):
    page(c, FULL, H)
    f = plot(c, (1.2, 1.35, 12.9, 6.9), (4.5, 5.8), (0, 1.15), (4.6, 4.8, 5.0, 5.2, 5.4, 5.6), (0, 0.25, 0.5, 0.75, 1.0), x="minutes", y="signal", grid=True)
    t = np.linspace(4.5, 5.8, 300)
    c.path(f.pts(t, peak(t, 5.0, 0.1) + peak(t, 5.22, 0.1, 0.3)), color=TRACE, width=2.0)
    model(c, 13.0, 7.25)
