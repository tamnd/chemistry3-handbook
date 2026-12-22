"""F3, Chapter 3, fig:sca-three-views. One result in three views: the piece, the crowd, the symbols."""

from _f3_03 import COUNTS, FIVE, MEAN, READ, SPREAD, M, S, percent, tint

from chb.figlib import FULL, figure
from chb.figlib import chem as ch

SPOTS = [(2.6, 6.9), (5.0, 6.9), (7.4, 6.9), (3.8, 5.85), (6.2, 5.85), (3.8, 4.55), (6.2, 4.55), (2.6, 3.5),
         (5.0, 3.5), (7.4, 3.5)]


@figure("f3-03-three-views-scatter", size=(FULL, 2.3), panels=3, cols=3, kind="three-views",
        alt="Three pictures of one result. What you see: a square piece of metal with ten marked spots, and a display with "
            "0.071 percent. What the crowd does: a pile of 100 dots, with one of the dots at 0.071 marked. What the "
            "symbols say: this result is 0.071 percent, the mean is 0.0678 percent, and the standard deviation 0.0030.")
def three_views_scatter(cs):
    see, crowd, says = ch.three_views(*cs)
    crowd.caption = "what the crowd does"
    see.polygon([(1.2, 2.5), (8.4, 2.5), (8.4, 7.9), (1.2, 7.9)], fill=tint("ink", 0.86), width=0.9)
    see.path([(1.2, 7.9), (1.7, 8.35), (8.9, 8.35), (8.9, 2.95), (8.4, 2.5)], width=0.7)
    see.segment((8.4, 7.9), (8.9, 8.35), width=0.7)
    for i, p in enumerate(SPOTS):
        see.circle(p, 0.2, color="ink", width=0.5, fill=MEAN if i == 1 else "white")
    see.rounded_rect(2.2, 0.45, 7.8, 1.85, 0.15, width=0.8, fill="white")
    see.label((5.0, 1.15), rf"{percent(FIVE[1])}\ \%", pos="center")

    def x(v):
        return 0.55 + 8.9 * (v - 61) / 22

    crowd.segment((0.3, 1.5), (9.7, 1.5), width=0.5)
    for v, n in COUNTS.items():
        for j in range(n):
            one = v == 71 and j == n - 1
            crowd.point((x(v), 1.72 + 0.39 * j), color=MEAN if one else READ, r=1.9 if one else 1.15)
    for t in (64, 70, 76, 82):
        crowd.tick((x(t), 1.5))
        crowd.label((x(t), 1.5), percent(t), pos="below", size="footnotesize", tick=True)

    says.label((5.0, 7.6), rf"x = {percent(71)}\ \%", pos="center", color=MEAN)
    says.label((5.0, 6.2), rf"\bar{{x}} = {M / 1000:.4f}\ \%", pos="center")
    says.label((5.0, 4.8), rf"s = {S / 1000:.4f}\ \%", pos="center", color=SPREAD)

    def z(v):
        return 5.0 + 0.62 * (v - M)

    says.segment((0.5, 2.4), (9.5, 2.4), width=0.5)
    says.segment((z(M - S), 2.4), (z(M + S), 2.4), color=SPREAD, width=3.0)
    says.segment((z(M), 2.05), (z(M), 2.75), width=1.0)
    says.point((z(71), 2.4), color=MEAN, r=2.4)
    says.label((z(M), 2.0), r"\bar{x}", pos="below")
    says.label((z(M - S), 2.4), r"\bar{x}-s", pos="above", color=SPREAD, gap=5)
    says.label((z(M + S), 2.4), r"\bar{x}+s", pos="above", color=SPREAD, gap=5)
