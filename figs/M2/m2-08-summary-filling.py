"""M2, Chapter 8, fig:mse-summary. Five small pictures: filling, warmth, colour, foreign atoms, and a half-full band that insulates."""

from _m2_08 import (
    ANTI,
    ATOM,
    ELECTRON,
    FILL,
    FULL,
    HOLE,
    MARK,
    card,
    dot,
    figure,
    look,
    np,
    page,
    passes,
    pl,
    rungs,
    say,
)


@figure("m2-08-summary-filling", size=(FULL, 3.5), kind="drawing",
        alt="Five small pictures. Filling: a half-full band, a full band with a small gap, a full band with a wide gap. Warmth: one curve rises and one falls. Colour: a step in the light with "
            "coloured squares from white to black. Foreign atoms: one blue electron under the upper band. Where it fails: ions with one electron each and one with two.")
def summary(c):
    page(c, FULL, 3.5)
    for box, words in (((0.2, 4.6, 6.5, 8.7), "filling"), ((6.9, 4.6, 13.2, 8.7), "warmth"), ((0.2, 0.2, 4.35, 4.3), "colour"),
                       ((4.65, 0.2, 8.8, 4.3), "foreign atoms"), ((9.1, 0.2, 13.2, 4.3), "where it fails")):
        card(c, *box, r=0.1)
        say(c, (box[0] + box[2]) / 2, box[3] - 0.35, words)
    for x, words, lo in ((1.4, "metal", None), (3.35, "semiconductor", 6.95), (5.35, "insulator", 7.4)):
        if lo is None:
            rungs(c, x, 1.2, 5.5, 7.7, 0.5, n=12)
        else:
            rungs(c, x, 1.2, 5.5, 6.6 if lo < 7 else 6.3, 1, n=6 if lo < 7 else 5)
            rungs(c, x, 1.2, lo, 8.0, 0, n=6 if lo < 7 else 4)
        say(c, x, 5.05, words)
    f = pl.Frame(c, (300, 330), (0, 3.2), box=(7.6, 5.5, 11.0, 8.0))
    f.axes(x="", y="", xticks=[], yticks=[])
    t = np.linspace(300, 328, 40)
    grow = np.exp(6499 * (1 / 300 - 1 / t))
    c.path([f(x, v) for x, v in zip(t, grow, strict=True) if v < 3.1], color=ELECTRON, width=1.8)
    c.path([f(x, 300 / x) for x in t], color=ANTI, width=1.8)
    say(c, 10.65, 7.6, "more carriers", pos="right")
    say(c, 11.1, f(0, 0.9)[1], "shorter path", pos="right")
    say(c, 9.3, 5.05, "temperature")
    for i, nm in enumerate((350, 440, 512, 560, 620, 730)):
        card(c, 0.5 + 0.6 * i, 2.5, 1.0 + 0.6 * i, 3.3, color=ATOM, fill=look(passes(nm)), r=0.04)
    c.path([(0.6, 2.15), (3.95, 2.15)], color="ink", width=0.9, arrow="->")
    say(c, 2.27, 1.75, "smaller gap")
    say(c, 2.27, 0.9, r"$\lambda = 1240/E_\mathrm{g}$")
    rungs(c, 6.72, 2.0, 0.9, 1.75, 1, n=5)
    rungs(c, 6.72, 2.0, 2.75, 3.6, 0, n=5)
    c.segment((6.5, 2.4), (6.94, 2.4), color="ink", width=1.2)
    dot(c, 6.72, 2.4, ELECTRON, r=0.12)
    c.path([(6.72, 2.53), (6.72, 2.85)], color=ELECTRON, width=1.1, arrow="->")
    say(c, 6.72, 0.52, "one in five million")
    for i in range(4):
        x = 9.75 + 0.93 * i
        c.circle((x, 2.4), 0.38, color=ANTI if i == 2 else ATOM, width=1.4 if i == 2 else 0.7, fill="#F3F4F6", layer=FILL)
        if i == 1:
            c.circle((x, 2.4), 0.11, color=HOLE, width=1.1, fill="white", layer=MARK)
        else:
            for s in ((-0.15, 0.15) if i == 2 else (0,)):
                dot(c, x + s, 2.4, ELECTRON, r=0.1)
    say(c, 11.15, 0.9, "two on one ion", "cost $U$")
