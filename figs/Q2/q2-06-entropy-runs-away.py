"""Q2, Chapter 6, fig:ens-runs-away. TS of a soft spring, of a free turn and of the mix between them."""

from _q2_06 import FULL, GREY, MEASURED, ROOM, SHAKE, SMALL, TURN, figure, graph, log10, num, page, ring, words

H = 3.2
KJ = ROOM / 1000
assert [f"{KJ * num.shake(w):.2f}" for w in (200, 100, 50, 20, 10)] == ["2.66", "4.31", "6.01", "8.28", "9.99"]
assert [f"{KJ * num.mixed(w):.2f}" for w in (50, 20, 10)] == ["4.51", "5.56", "6.41"]


@figure("q2-06-entropy-runs-away", size=(FULL, H), kind="graph",
        alt="Three curves of T times S against the wavenumber on an axis with equal factors from 5 to 400 per centimetre. The spring rises without limit to the left: 4.3 kilojoules per mole at 100, 8.3 at 20, "
            "10.0 at 10. The free turn rises more slowly. The mix follows the spring on the right of 100 and the free turn on the left: 5.6 at 20 and 6.4 at 10.")
def f(c):
    page(c, H)
    t = (5, 10, 20, 50, 100, 200, 400)
    g = graph(c, (1.3, 1.45, 12.9, 7.0), (log10(5), log10(400)), (0, 12), [log10(v) for v in t], [0, 2, 4, 6, 8, 10, 12],
              r"wavenumber in cm$^{-1}$, equal factors", r"$TS$ in kJ/mol at 298.15 K", xticklabels=[str(v) for v in t])
    xs = [log10(5) + (log10(400) - log10(5)) * i / 120 for i in range(121)]
    c.path([g(x, KJ * num.free(10**x)) for x in xs], color=TURN, width=1.4, dash="dashed")
    c.path([g(x, KJ * num.shake(10**x)) for x in xs], color=SHAKE, width=1.8)
    c.path([g(x, KJ * num.mixed(10**x)) for x in xs], color=MEASURED, width=2.0)
    for w in (10, 20, 50):
        for fn, color in ((num.shake, SHAKE), (num.mixed, MEASURED)):
            p = g(log10(w), KJ * fn(w))
            ring(c, p, color=color)
            words(c, p[0] + (0.15 if fn is num.shake else -0.12), p[1] + (0.24 if fn is num.shake else -0.3), f"{KJ * fn(w):.1f}",
                  pos="right" if fn is num.shake else "left", size=SMALL, color=color)
    words(c, *g(log10(27), 9.6), "spring: no limit on the left", pos="right", color=SHAKE)
    words(c, *g(log10(5.6), 3.6), "free turn", pos="right", color=TURN)
    words(c, *g(log10(130), 5.3), "the mix", pos="right")
    a = g(log10(100), 0)
    c.segment((a[0], a[1]), (a[0], g(0, 12)[1]), color=GREY, width=0.7, dash="dotted")
    words(c, a[0] + 0.12, g(0, 11.2)[1], "half and half", pos="right", size=SMALL, color=GREY)
