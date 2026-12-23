"""A2, Chapter 11, fig:noe-hidden. The CH3 line of a second substance with 10, 3 and 0.5 percent beside noise. A simulation."""

from _a2_11 import FULL, GREY, PROTON, Sheet, Signal, figure, fmt, frames, np, page, spectra, thin, words

SCATTER, ROOF = 0.25, 13.0                                               # the first line has the height 100; the sheet ends at ROOF


@figure("a2-11-hidden-tenth", size=(FULL, 2.8), aspect="auto", kind="spectrum",
        alt="Three windows from 2.32 to 2.18 ppm with the same noise. At 2.21 the line of the first substance goes out at the top. At 2.28 a "
            "second line has the height 10 in the first window, 3 in the second and 0.5 in the third, where it is hardly taller than "
            "the bumps of the noise beside it.")
def hidden(c):
    page(c, FULL, 2.8)
    for k, (share, (x, a, b)) in enumerate(zip((10, 3, 0.5), frames(c, ("10 percent", "3 percent", "0.5 percent"), 6.3), strict=True)):
        left, right = 2.32, 2.18
        s = Sheet(c, (a + (0.75 if k == 0 else 0.25), b - 0.2, 1.25, 5.9), left, right, "proton", (2.3, 2.25, 2.2), "shift in ppm", PROTON, mark=False)
        v = np.linspace(left, right, 701)
        f = spectra.nmr((Signal(2.21, 100), Signal(2.28, share)), 500.0, 1.0)
        scale = 100 / f(2.21)
        y = np.array([f(t) for t in v]) * scale + SCATTER * np.random.default_rng(7).normal(size=v.size)
        c.path(thin([(s.x(p), s.y((min(q, ROOF) + 1) / (ROOF + 1))) for p, q in zip(v, y, strict=True)]), color=PROTON, width=0.7)
        c.arrow((s.x(2.28), s.y((share + 3.2) / (ROOF + 1)) + 0.35), (s.x(2.28), s.y((share + 2.0) / (ROOF + 1)) + 0.05), color="ink", width=1.0)
        words(c, s.x(2.226), s.y(0.95), "100", colour=GREY)
        if k == 0:
            for t in (0, 5, 10):
                q = s.y((t + 1) / (ROOF + 1))
                c.tick((s.box[0], q), (1, 0), length=5)
                c.label((s.box[0], q), fmt(t), pos="left", size="footnotesize", gap=3.4, tick=True)
            c.segment((s.box[0], s.y(0)), (s.box[0], s.y(1)), color="ink", width=0.6)
