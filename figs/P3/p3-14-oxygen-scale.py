"""P3, Chapter 14, fig:cou-oxygen-scale. Four lines of the map over the lines of equal pressure of oxygen."""

from _p3_14 import (
    COLOUR,
    FULL,
    GREY,
    R,
    draw_line,
    figure,
    math,
    name,
    names_right,
    page,
    pl,
    words,
)

H = 3.6
POWERS = (-5, -10, -15, -20, -30, -40, -60, -100)


@figure("p3-14-oxygen-scale", size=(FULL, H), kind="graph",
        alt="The lines of copper oxide, tin oxide, zinc oxide and aluminium oxide from 298 to 1600 K. Under them thin grey lines run out from one point at zero kelvin and zero energy; each is one pressure of oxygen, from ten to the minus 5 "
            "bar to ten to the minus 100 bar. At 1000 K copper oxide lies near ten to the minus 10, tin oxide near minus 19, zinc oxide near minus 26, and aluminium oxide near minus 47.")
def scale(c):
    page(c, FULL, H)
    f = pl.Frame(c, (0, 1600), (-1200, 0), box=(1.6, 0.95, 10.4, 8.3))
    f.axes("T", r"\Delta G^\circ", "K", "kJ", xticks=range(0, 1601, 200), yticks=range(-1200, 1, 200), over=0.25, grid=False)
    marks = []
    for n in POWERS:
        slope = R * math.log(10) * n / 1000
        t = min(1600, -1200 / slope)
        c.segment(f(0, 0), f(t, slope * t), color="muted", width=0.6)
        if t == 1600:
            marks.append((tuple(f(1600, slope * 1600)), f"$10^{{{n}}}$", GREY))
        else:
            c.text(f(t, slope * t) + (0.04, 0.08), f"$10^{{{n}}}$", pos="above right", color=GREY, size="footnotesize", gap=1)
    ends = [(draw_line(c, f, x, width=2.0), name(x), COLOUR[x]) for x in ("Cu2O", "SnO2", "ZnO", "Al2O3")]
    c.segment(f(1000, -1200), f(1000, 0), color="muted", width=0.7, dash="dashed")
    names_right(c, ends + marks, 11.6)
    words(c, (12.35, 8.75), "bar", colour=GREY)
