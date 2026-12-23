"""P3, Chapter 14, fig:cou-kink-at-melting. The line of zinc with its melting and its boiling point."""

from _p3_14 import COLOUR, FULL, draw_line, figure, gibbs, page, pl, words

H = 3.1
MELTS, BOILS = 692.7, 1180


@figure("p3-14-kink-at-melting", size=(FULL, H), kind="graph",
        alt="The line of zinc from 600 to 1800 K. It rises from minus 580 to minus 453 kilojoules at 1180 K. A dot at 693 K marks melting, and no bend can be seen there. At 1180 K zinc boils and the line turns up; it ends "
            "at minus 207 kilojoules at 1800 K. A dashed line goes on straight from the kink.")
def kink(c):
    page(c, FULL, H)
    f = pl.Frame(c, (600, 1800), (-600, -200), box=(1.6, 0.95, 11.6, 6.9))
    f.axes("T", r"\Delta G^\circ", "K", "kJ", xticks=range(600, 1801, 200), yticks=range(-600, -199, 100), over=0.25)
    blue = COLOUR["ZnO"]
    draw_line(c, f, "ZnO", t0=600, t1=1800, width=2.2)
    rise = (gibbs("ZnO", 1100) - gibbs("ZnO", 900)) / 200
    c.segment(f(BOILS, gibbs("ZnO", BOILS)), f(1800, gibbs("ZnO", BOILS) + rise * (1800 - BOILS)), color=blue, width=1.0, dash="dashed")
    for t, text, dy, dx in ((MELTS, ["zinc melts,", "693 K"], 62, 60), (BOILS, ["zinc boils,", "1180 K"], 65, 0)):
        p = f(t, gibbs("ZnO", t))
        c.points([p], r=3, color=blue)
        q = f(t + dx, gibbs("ZnO", t) + dy)
        c.segment(p + (0, 0.12), q - (0, 0.45), color="muted", width=0.6)
        words(c, q, text)
    words(c, f(960, -545), ["one gas goes in:", "$0.21$ kJ for each K"], pos="right", colour=blue)
    words(c, f(1400, -300), ["three gases go in:", "$0.41$ kJ for each K"], pos="left", colour=blue)
    words(c, f(1470, -432), "if zinc stayed a liquid", pos="right", colour="mutedtext", size="footnotesize")
