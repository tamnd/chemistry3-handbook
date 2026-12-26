"""F7, Chapter 14, fig:flx-valleys. The energy along the way of the nitrogen atom, and the lowest levels, computed for this curve."""

from _f7_14 import HILL, OUT, TURN, page, wells, words

from chb.figlib import FULL, figure


@figure("f7-14-curve-with-two-valleys", size=(FULL, 3.0), kind="graph",
        alt="A curve with two equal valleys and a hill of 2020 reciprocal centimetres between them. The valleys lie at a height of the nitrogen atom of plus and minus 0.38 angstroms. Two levels that are too near to be told apart lie at 590 above the bottom, and a pair with a small distance lies at 1597 and 1666, still below the top.")
def curve(c):
    page(c, FULL, 3.0)
    x, v, levels, _ = wells()
    X, Y = (lambda a: 6.5 + 6.6 * a), (lambda e: 1.3 + e / 440)
    c.arrow((1.35, 1.3), (12.0, 1.3), width=1.0)
    c.arrow((1.35, 1.3), (1.35, 7.35), width=1.0)
    for a in (-0.6, -0.4, -0.2, 0, 0.2, 0.4, 0.6):
        c.segment((X(a), 1.3), (X(a), 1.18), width=0.8)
        c.label((X(a), 0.92), f"{a:g}", pos="center", size="small")
    for e in (0, 500, 1000, 1500, 2000, 2500):
        c.segment((1.35, Y(e)), (1.23, Y(e)), width=0.8)
        c.text((1.1, Y(e)), str(e), size="small", pos="left", gap=0)
    c.text((6.5, 0.38), "height of N above the plane, Å", size="small")
    c.text((1.6, 7.3), "energy, cm⁻¹", size="small", pos="right", gap=0)
    keep = [(X(a), Y(e)) for a, e in zip(x, v, strict=True) if e < 2620]
    c.path(keep, color="ink", width=2.0)
    for e in levels:
        inside = [a for a, b in zip(x, v, strict=True) if b < e and a > 0]
        for s in (-1, 1):
            c.segment((X(s * inside[0]), Y(e)), (X(s * inside[-1]), Y(e)), color=TURN, width=1.6)
        c.segment((X(-inside[0]), Y(e)), (X(inside[0]), Y(e)), color=TURN, width=0.8, dash="dashed")
    words(c, (11.7, Y(589)), ("two levels", "1.4 apart"), color=TURN)
    words(c, (11.7, Y(1632)), ("two levels", "69 apart"), color=TURN)
    c.text((X(0), Y(HILL) + 0.3), "2020", size="small")
    words(c, (X(-OUT), Y(1050)), ("N below",))
    words(c, (X(OUT), Y(1050)), ("N above",))
    assert abs(levels[1] - levels[0] - 1.36) < 0.02 and abs(levels[3] - levels[2] - 69) < 0.6
