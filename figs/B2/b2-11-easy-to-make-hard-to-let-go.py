"""B2, Chapter 11, fig:mtc-easy. Where the climb to ATP stands, in water and in the enzyme."""

from _b2_11 import GIBBS, GREY, TURN, lines, page, say
from chb.figlib import FULL, figure

H = 3.0


@figure("b2-11-easy-to-make-hard-to-let-go", size=(FULL, H), kind="energy-profile",
        alt="A sketch of the price along the way. A dashed line, in water: from ADP and phosphate straight up by 50 kilojoules per mole to ATP. A "
            "strong line, in the enzyme: ADP and phosphate in the pocket stand a little higher, ATP in the tight pocket stands at nearly the same "
            "height, and the climb comes at the end, where the pocket opens and lets ATP go. Both lines end at the same height.")
def draw(c):
    page(c, FULL, H)
    s = 0.074
    base = 1.75
    stations = ((0.9, 2.9, 0), (4.0, 6.2, 6), (7.3, 9.5, 8), (10.9, 12.9, 50))
    path = []
    for x0, x1, e in stations:
        path += [(x0, base + s * e), (x1, base + s * e)]
    c.path(path[1:-1], color=GREY, width=1.0, dash="dotted")
    c.path([(2.9, base), (4.4, base + 50 * s), (10.9, base + 50 * s)], color=GREY, width=1.2, dash="dashed")
    for x0, x1, e in stations:
        c.segment((x0, base + s * e), (x1, base + s * e), color=TURN if 0 < e < 50 else "ink", width=3.0)
    say(c, 7.3, base + 50 * s + 0.3, "in water: the climb is in the making", color=GREY)
    lines(c, 1.9, base - 0.4, ("ADP and phosphate", "in water"))
    lines(c, 5.1, base + 6 * s - 0.4, ("ADP and phosphate", "in the loose pocket"))
    lines(c, 8.4, base + 8 * s - 0.4, ("ATP", "in the tight pocket"))
    lines(c, 11.9, base + 50 * s + 0.75, ("ATP", "in water"))
    c.arrow((10.2, base + 9 * s), (10.8, base + 46 * s), color=TURN, width=2.4)
    say(c, 9.95, base + 30 * s, "the shaft pays here", "left", TURN)
    c.segment((12.4, base), (13.1, base), color="light", width=0.8)
    c.arrow((12.75, base + 0.05), (12.75, base + 50 * s - 0.08), color=GIBBS, width=1.8)
    say(c, 12.6, base + 14 * s, "50 kJ/mol", "left", GIBBS)
    say(c, 6.8, 0.35, "a sketch: only the two ends are fixed by the cell", color="mutedtext")
