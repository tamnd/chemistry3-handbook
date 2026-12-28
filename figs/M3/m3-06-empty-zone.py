"""M3, Chapter 6, fig:jnc-empty-zone. The width of the empty zone in silicon at 300 K against the number of foreign atoms, a model."""

from _m3_06 import ANTI, ELECTRON, FULL, MARK, figure, note, np, page, pl, say, width

assert round(width(1e17)) == 147 and round(width(1e19), 1) == 16.6 and round(width(1e15), -1) == 1240


@figure("m3-06-empty-zone", size=(FULL, 3.0), kind="graph",
        alt="The width of the empty zone in nanometres against the number of foreign atoms in a cubic centimetre, both in powers of ten. The line falls from about 1240 nanometres at ten to "
            "the fifteenth to 17 at ten to the nineteenth. A dot marks 147 nanometres at ten to the seventeenth.")
def zone(c):
    page(c, FULL, 3.0)
    f = pl.Frame(c, (15, 19), (1, 3.4), box=(2.0, 1.4, 12.4, 6.6))
    f.axes(x="", y="", xticks=[15, 16, 17, 18, 19], xticklabels=[rf"$10^{{{k}}}$" for k in range(15, 20)], yticks=[1, 2, 3], yticklabels=["10", "100", "1000"])
    xs = np.linspace(15, 19, 100)
    c.path([f(x, np.log10(width(10**x))) for x in xs], color=ELECTRON, width=2.0)
    for n, words, pos, dx, dy in ((1e15, "1240 nm", "right", 0.3, 0.15), (1e17, "147 nm, the example", "right", 0.25, 0.25), (1e19, "17 nm", "left", -0.1, 0.55)):
        p = f(np.log10(n), np.log10(width(n)))
        c.circle(p, 0.11, color=ANTI, width=1, fill=ANTI, layer=MARK)
        say(c, p[0] + dx, p[1] + dy, words, pos=pos)
    say(c, f(15.3, 0)[0], f(0, 1.6)[1], "100 times more foreign atoms,", "a zone about 10 times thinner", pos="right")
    say(c, 7.2, 0.35, "foreign atoms in 1 cm³, the same on both sides")
    say(c, 0.3, 7.25, "width of the empty zone / nm", pos="right")
    note(c, 12.5, 7.25, "model")
