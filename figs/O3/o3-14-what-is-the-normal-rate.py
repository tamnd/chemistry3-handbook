"""O3, Chapter 14: what is the normal rate."""

from _o3_14 import rates
from _o3_14_draw import FULL, page, GREY, lines, math, OUT, POINT, words, figure


@figure("o3-14-what-is-the-normal-rate", size=(FULL, 2.35), aspect="auto", kind="graph",
        alt="Four rates on a scale of powers of ten. The ring of six has 4.9, the endo ester 8.3, the ring of five 158 and "
            "the exo ester 2300, all in units of ten to the minus eight per second.")
def what_is_the_normal_rate(c):
    page(c, FULL, 2.35)
    k = rates()
    at = lambda v: 0.9 + 3.6 * math.log10(v)
    c.arrow((0.6, 1.5), (13.2, 1.5), color="ink", width=0.8)
    for e in range(4):
        c.segment((at(10 ** e), 1.5), (at(10 ** e), 1.38), color="ink", width=0.7)
        words(c, at(10 ** e), 1.1, f"{10 ** e:,}", "mutedtext")
    words(c, 6.9, 0.45, r"rate constant in $10^{-8}$ per second")
    for n, say, up, ink in (("cyclohexyl", "ring of six", 1.0, GREY), ("endo-2-norbornyl", r"\textit{endo}", 2.4, POINT), ("cyclopentyl", "ring of five", 1.0, GREY), ("exo-2-norbornyl", r"\textit{exo}", 1.0, OUT)):
        v = k[n]
        c.segment((at(v), 1.5), (at(v), 1.5 + up), color="muted", width=0.8)
        c.circle((at(v), 1.5), 0.1, fill=ink, color=ink, width=0.6, layer=5)
        lines(c, at(v), 1.5 + up + 0.5, [say, f"{v:.1f}" if v < 100 else f"{v:,.0f}" if v < 1000 else "2,300"], ink)
