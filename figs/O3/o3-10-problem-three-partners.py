"""O3, Chapter 10, fig:may-problem-lines. Three partners of a model."""

from _o3_10 import CENTRE, IN, OUT, at, dots, model, page, plot, spot, words

from chb.figlib import FULL, figure

H = 3.2
MODEL = {"P": ((10, 0.6), IN, "solid", 1), "Q": ((6, 1.0), OUT, "dashed", -1), "R": ((5, 0.8), CENTRE, "dash dot", -1)}


@figure("o3-10-problem-three-partners", size=(FULL, H), kind="graph",
        alt="Three rising lines from E = -10 to -3. P goes from 0 to 4.2, Q from -4 to 3, R from -4 to 1.6. Q and R meet at E = -10.")
def three(c):
    page(c, FULL, H)
    f = plot(c, (1.2, 1.25, 11.6, 7.1), (-10, -3), (-4, 5), range(-10, -2), range(-4, 6))
    c.segment(spot(f, -10, 0), spot(f, -3, 0), color="mutedtext", width=0.7)
    for name, (pair, ink, dash, _) in MODEL.items():
        f.curve(lambda e, p=pair: at(p, e), -10, -3, color=ink, width=1.5, dash=dash)
        dots(c, f, [(e, at(pair, e)) for e in (-10, -8, -6, -4)], ink)
        words(c, 11.75, spot(f, -3, at(pair, -3))[1], name, ink, "right")
    model(c, 13.2, 7.4)
