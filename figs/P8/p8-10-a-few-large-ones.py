"""P8, Chapter 10, fig:stl-few-large. How a few lumps rule the flicker."""

from _p8_10 import GRAIN, ORANGE, STRUT, Paper, dot, flicker, grains, means, page, says

from chb.figlib import figure

def seen(share):
    """What the flicker says for grains of 20 nm with a share of the mass in lumps of 200 nm."""
    return means([((1 - share) / 20.0 ** 3, 20.0), (share / 200.0 ** 3, 200.0)])[2]


@figure("p8-10-a-few-large-ones", size=(5.3, 3.0), kind="graph", aspect="auto",
     alt="A curve rises steeply from 20 nm and then bends toward 200 nm. The share of the mass in lumps goes from 0 to 10 percent. At 1 percent the flicker says 110 nm, at 5 percent 171, at 10 percent 185. A dashed line at 20 nm shows the grains of the liquid.")
def a_few_large_ones(c):
    page(c, 5.3, 3.0)
    assert [round(seen(s)) for s in (0.001, 0.01, 0.05, 0.1)] == [36, 110, 171, 185]
    p = Paper(c, (1.9, 12.7), (1.5, 6.6), (0, 10), (0, 210))
    p.bottom([0, 2, 4, 6, 8, 10], "share of the mass in lumps of 200 nm, \\%", grid=True)
    p.left([0, 50, 100, 150, 200], "size by the flicker, nm", grid=True)
    c.segment(p.at(0, 20), p.at(10, 20), color=GRAIN, width=1.4, dash="dashed")
    c.text((p.at(10, 0)[0] - 0.1, p.at(0, 33)[1]), STRUT + "nearly all grains: 20 nm", pos="left", color=GRAIN, gap=0)
    p.curve(lambda s: seen(s / 100), 0, 10, n=240, color=ORANGE, width=2.2)
    for s in (1, 5, 10):
        q = p.at(s, seen(s / 100))
        dot(c, q, "square", ORANGE)
        c.text((q[0] + (0.22 if s < 10 else 0), q[1] - (0.2 if s < 10 else 0.38)), STRUT + str(round(seen(s / 100))), pos="right" if s < 10 else "left", gap=0)
    says(c, 13.2, 7.25, "computed")
