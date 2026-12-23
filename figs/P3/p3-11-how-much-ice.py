"""P3, Chapter 11, fig:osm-how-much-ice. The lever at -10 degrees for a cup with 10 percent of salt."""

from _p3_11 import BRINE, ICE, dot, page, percent, physics, rect, strength, tint, words

from chb.figlib import WIDE, figure


@figure("p3-11-how-much-ice", size=(WIDE, 2.7), aspect="auto", kind="phase-map",
        alt="A scale of percent of salt from 0 to 16 with a beam over it. The beam rests on a pivot at 10. Its left end stands at 0 with a small block, ice, 29 percent. Its right end stands at 14.1 with a large block, brine, 71 percent. The arms are 10 and 4.1 long.")
def lever(c):
    page(c, WIDE, 2.7)
    w = percent(strength("NaCl", 10))
    assert round(w, 1) == 14.1 and round(100 * 10 / w) == 71
    f = physics.Frame(c, (0, 16), (0, 1), box=(1.6, 1.3, 10.2, 6.5))
    y = 1.45
    c.segment((1.4, y), (10.4, y), color="muted", width=0.9)
    for v in range(0, 17, 2):
        x = f(v, 0)[0]
        c.segment((x, y - 0.1), (x, y + 0.1), color="muted", width=0.9)
        words(c, x, y - 0.42, str(v), "mutedtext", size="footnotesize")
    words(c, 5.9, 0.45, "percent of salt, at −10 °C", "mutedtext")
    a, p, b = f(0, 0)[0], f(10, 0)[0], f(w, 0)[0]
    h = 2.9
    c.path([(p, h), (p - 0.45, y + 0.15), (p + 0.45, y + 0.15)], closed=True, fill=tint("#475569", 0.6), color="ink", width=0.9)
    c.segment((a, h), (b, h), color="ink", width=2.4)
    s = 1.95
    for x, share, col, name in ((a, 0.29, ICE, "ice"), (b, 0.71, BRINE, "brine")):
        r = s * share ** 0.5 / 2
        rect(c, x - r, h + 0.04, x + r, h + 0.04 + 2 * r, tint(col, 0.7), col, 1.1)
        words(c, x, h + 0.04 + r, f"{round(100 * share)}\\%", col)
        words(c, x, h + 2 * r + 0.42, name, col)
        c.segment((x, h), (x, y), color=col, width=0.7, dash="dotted")
    words(c, (a + p) / 2, h + 0.35, "arm 10")
    words(c, (p + b) / 2 - 0.2, h + 0.35, "4.1")
    words(c, p, h + 1.3, "the cup")
    c.arrow((p, h + 1.0), (p, h + 0.1), color="ink", width=0.9)
