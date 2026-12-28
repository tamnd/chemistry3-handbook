"""M3, Chapter 6, fig:jnc-slide. The gap of indium gallium nitride against the share of indium: the line, the bent line, and two lamps."""

from _m3_06 import (
    BACK,
    BEND,
    ELECTRON,
    FULL,
    MARK,
    ev,
    figure,
    mix,
    np,
    page,
    pl,
    say,
    tint,
    visible,
)

COLOURS = "real"
LAMPS = ((0.15, 435, "435 nm"), (0.25, 530, "530 nm"))                 # gorczyca2026
assert round(mix(0.5), 2) == 1.70 and round(mix(0.5, 0), 2) == 2.06


@figure("m3-06-slide-the-mixture", size=(FULL, 3.3), kind="graph",
        alt="The gap in electronvolts from 3.42 without indium to 0.70 with indium only. A dashed line joins the ends straight, and a full line sags below it, to 1.70 in the middle. Two dots mark "
            "lamps: 15 percent indium with 435 nanometres on the bent line, 25 percent with 530 nanometres a little below it.")
def slide(c):
    page(c, FULL, 3.3)
    f = pl.Frame(c, (0, 1), (0, 4), box=(1.4, 1.5, 12.5, 7.4))
    for nm in range(400, 700, 4):
        a, b = f(0, ev(nm + 4)), f(1, ev(nm))
        c.polygon([(a[0], a[1]), (b[0], a[1]), (b[0], b[1] + 0.01), (a[0], b[1] + 0.01)], color=None, fill=tint(visible(nm + 2), 0.55), layer=BACK)
    f.axes(x="", y="", xticks=[0, 0.2, 0.4, 0.6, 0.8, 1], xticklabels=["0", "0.2", "0.4", "0.6", "0.8", "1"], yticks=[0, 1, 2, 3, 4])
    xs = np.linspace(0, 1, 101)
    c.path([f(x, mix(x, 0)) for x in xs], color="ink", width=1.2, dash="dashed")
    c.path([f(x, mix(x)) for x in xs], color=ELECTRON, width=2.0)
    for x, nm, words in LAMPS:
        p = f(x, ev(nm))
        c.circle(p, 0.14, color="ink", width=1, fill=visible(nm), layer=MARK)
        say(c, p[0] - 0.22, p[1] - 0.25, words, pos="left")
    say(c, f(0.62, 0)[0], f(0, 2.1)[1], "straight line, model", pos="right")
    say(c, f(0.13, 0)[0], f(0, 1.62)[1], f"with the bend {BEND} eV,", "model", pos="right")
    say(c, 6.9, 0.45, "share of indium, x")
    say(c, 0.3, 8.0, "gap / eV", pos="right")
