"""A2, Chapter 11, fig:noe-ruler-noise. The curve of the sixth power with the scatter of a spectrum. A simulation."""

from _a2_11 import FULL, GREY, PROTON, Sheet, figure, fmt, np, page, tint, words

SCATTER = 3.0


@figure("a2-11-ruler-with-noise", size=(FULL, 3.0), aspect="auto", kind="graph",
        alt="The effect against the distance from 2 to 5 angstroms, cut at 45, with one point for each fifth of an angstrom. A grey band "
            "from minus 9 to 9 shows three times the scatter. Up to 2.8 angstroms the points stand above the band. From about 3 angstroms "
            "on they lie in it and jump up and down round zero.")
def noise(c):
    page(c, FULL, 3.0)
    s = Sheet(c, (1.6, 13.1, 1.25, 7.2), 2.2, 5.1, "", (2.5, 3, 3.5, 4, 4.5, 5), "distance between the two protons in Å", PROTON)
    y = lambda v: s.y((v + 12) / 72)
    c.polygon([(1.6, y(-3 * SCATTER)), (13.1, y(-3 * SCATTER)), (13.1, y(3 * SCATTER)), (1.6, y(3 * SCATTER))], color=None, fill=tint(GREY, 0.8))
    c.segment((1.6, 1.25), (1.6, 7.2), color="ink", width=0.6)
    c.segment((1.6, y(0)), (13.1, y(0)), color=GREY, width=0.7)
    for t in (0, 20, 40):
        c.tick((1.6, y(t)), (1, 0), length=5)
        c.label((1.6, y(t)), fmt(t), pos="left", size="footnotesize", gap=3.4, tick=True)
    words(c, 1.6, 7.5, "effect")
    r = np.linspace(2.2, 5.1, 140)
    c.path([(s.x(v), y(100 * (2 / v) ** 6)) for v in r], color=PROTON, width=1.2, dash="dashed")
    at = np.arange(2.2, 5.05, 0.2)
    seen = 100 * (2 / at) ** 6 + SCATTER * np.random.default_rng(11).normal(size=at.size)
    for v, h in zip(at, seen, strict=True):
        c.segment((s.x(v), y(h - SCATTER)), (s.x(v), y(h + SCATTER)), color=PROTON, width=0.9)
        c.point((s.x(v), y(h)), color=PROTON, r=2.6)
    words(c, 10.3, y(3 * SCATTER) + 0.35, "here the noise is as large as the effect")
