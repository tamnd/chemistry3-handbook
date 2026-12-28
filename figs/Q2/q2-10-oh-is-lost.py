"""Q2, Chapter 10, fig:irn-oh. The OH proton of ethanol: computed alone, measured in six solvents."""

from _q2_10 import FULL, GREY, HYBRID, SMALL, computed, measured, page, place_names, sigma, tms, words

from chb.figlib import figure


SOLVENTS = (("C$_6$D$_6$", 0.50), ("CDCl$_3$", 1.32), ("CD$_3$CN", 2.47), ("THF-d$_8$", 3.30), ("(CD$_3$)$_2$CO", 3.39), ("(CD$_3$)$_2$SO", 4.63))


@figure("q2-10-oh-is-lost", size=(FULL, 2.7), kind="graph",
        alt="Seven rows on a scale of proton shifts from 6 to minus 1. The first row has the computed OH proton of one ethanol molecule in empty space. The six others "
            "have the measured shift in six solvents, from 0.50 in heavy benzene to 4.63 in heavy dimethyl sulfoxide.")
def fig(c):
    page(c, FULL, 2.7)
    ref = tms(symbol="H")
    mean = 0
    for name, share in (("ethanol-anti", 1 / 3), ("ethanol-gauche", 2 / 3)):
        mean += share * (ref - next(v for n, (_, v) in zip(place_names(name), sigma(name)) if n == "OH"))

    def x(v):
        return 3.6 + 9.4 * (5.5 - v) / 6.5
    c.segment((3.6, 1.3), (13.0, 1.3), width=0.9)
    for t in range(-1, 6):
        c.segment((x(t), 1.3), (x(t), 1.2), width=0.8)
        words(c, x(t), 0.95, str(t).replace("-", "$-$"), size=SMALL)
    words(c, 8.3, 0.4, "shift of the OH proton / ppm")
    for i, (name, v) in enumerate((("one molecule", mean), *SOLVENTS)):
        y = 6.2 - 0.72 * i
        words(c, 3.4, y, name, pos="left", color=HYBRID if i == 0 else "ink")
        c.segment((3.6, y), (13.0, y), color=GREY, width=0.3)
        (computed if i == 0 else measured)(c, [(x(v), y)], **({"color": HYBRID} if i == 0 else {}))
        words(c, x(v) - 0.2, y + 0.24, f"{v:.2f}", pos="left", size=SMALL, color=HYBRID if i == 0 else "ink")
