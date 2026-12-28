"""Q2, Chapter 6, fig:ens-shake. The entropy of one spring against its wavenumber."""

from _q2_06 import FULL, GREY, SHAKE, SMALL, figure, graph, num, page, rect, ring, words

H = 2.9
assert [f"{num.shake(w):.2f}" for w in (50, 100, 200, 500, 1000)] == ["20.16", "14.45", "8.92", "2.80", "0.39"]


@figure("q2-06-shake-from-a-wave", size=(FULL, H), kind="graph",
        alt="A curve that falls from more than 30 joules per kelvin and mole at 15 per centimetre to 14.5 at 100, 8.9 at 200, 2.8 at 500 and 0.4 at 1000. The part left of 100 is "
            "shaded: soft. The part right of 1500 is shaded: stiff, nearly nothing.")
def f(c):
    page(c, H)
    g = graph(c, (1.3, 1.35, 12.9, 6.2), (0, 2000), (0, 35), [0, 100, 200, 500, 1000, 1500, 2000], [0, 5, 10, 15, 20, 25, 30, 35],
              r"wavenumber of the spring in cm$^{-1}$", r"$S_\mathrm{shake}$ of one spring in J/(mol K) at 298.15 K")
    a, b = g(0, 0), g(100, 35)
    rect(c, a[0], a[1], b[0], b[1], color=None, fill=SHAKE, k=0.88, layer=0)
    c.path([g(w, num.shake(w)) for w in [*range(9, 60, 3), *range(60, 400, 10), *range(400, 2001, 50)]], color=SHAKE, width=1.8)
    for w in (50, 100, 200, 500, 1000):
        p = g(w, num.shake(w))
        ring(c, p, color=SHAKE)
        words(c, p[0] + 0.18, p[1] + 0.22, f"{num.shake(w):.1f}", pos="right", size=SMALL)
    words(c, 2.15, 5.85, "soft: here one spring counts as much as the whole difference between two gases", pos="right", size=SMALL, color=SHAKE)
    words(c, g(1650, 0)[0], g(0, 3.2)[1], "stiff: nearly nothing", size=SMALL, color=GREY)
