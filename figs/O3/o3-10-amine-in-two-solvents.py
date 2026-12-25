"""O3, Chapter 10, fig:may-amine. The lines of propan-1-amine in water and in dimethyl sulfoxide."""

from _o3_10 import CENTRE, GREY, IN, at, dots, page, partner, plot, spot, words

from chb.figlib import FULL, figure

H = 2.8
W, D = partner("propan-1-amine"), partner("propan-1-amine", "dimethyl sulfoxide")


@figure("o3-10-amine-in-two-solvents", size=(FULL, H), kind="graph",
        alt="Two rising lines of lg k against E. The line in dimethyl sulfoxide lies above the line in water, by a factor of 67 at E = -9.45 and a factor of 140 at E = -5.53.")
def amine(c):
    page(c, FULL, H)
    f = plot(c, (1.2, 1.25, 10.0, 6.0), (-11, -3), (0, 9), range(-11, -2), range(0, 10, 2))
    for pair, ink, dash, t in ((W, IN, "solid", "in water"), (D, CENTRE, "dashed", "in dimethyl sulfoxide")):
        f.curve(lambda e, p=pair: at(p, e), -11, -3, color=ink, width=1.5, dash=dash)
        dots(c, f, [(e, at(pair, e)) for e in (-9.45, -5.53)], ink)
        words(c, 10.1, spot(f, -3, at(pair, -3))[1], t, ink, "right")
    for e in (-9.45, -5.53):
        p, q = spot(f, e, at(W, e)), spot(f, e, at(D, e))
        c.arrow(p + (0, 0.1), q - (0, 0.1), color=GREY, width=0.9, both=True)
        v = 10 ** (at(D, e) - at(W, e))
        words(c, q[0] - 0.1, q[1] + 0.35, f"times {float(f'{v:.2g}'):.0f}", GREY, "left")
