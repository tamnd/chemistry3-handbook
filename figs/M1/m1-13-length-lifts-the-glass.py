"""M1, Chapter 13, fig:hrd-length-lifts-the-glass. The measured glass transition of a polycarbonate from carbon dioxide against the number average."""

from _m1_13 import CRYSTAL, GREY, ONE, dot, graph, page, words

from chb.figlib import FULL, figure


DATA = ((9.3, 81), (16, 82), (37, 86), (76, 87))


@figure("m1-13-length-lifts-the-glass", size=(FULL, 2.7), kind="graph",
        alt="Glass transition against the number average up to 85 kilograms per mole. Four measured points: 81, 82, 86 and 87 degrees Celsius at 9.3, 16, 37 and 76. A curve rises fast at first and then comes "
            "close to a dashed line at 87.5 degrees.")
def lifts(c):
    page(c, FULL, 2.7)
    f = graph(c, (0, 85), (76, 90), (1.3, 1.3, 13.2, 6.0), [0, 20, 40, 60, 80], [76, 80, 84, 88], "number average, kg/mol", "glass transition, °C", down=0.95)
    curve = lambda m: 87.5 - 66 / m  # noqa: E731
    assert max(abs(curve(m) - t) for m, t in DATA) < 1.5
    f.curve(curve, 5.8, 85, color=CRYSTAL, width=1.8, n=300)
    c.segment(f(0, 87.5), f(85, 87.5), color=GREY, width=1.1, dash="dashed")
    for p in DATA:
        dot(c, f(*p), "circle", ONE, r=0.12)
    x, y = f(18, 87.5)
    words(c, x, y + 0.36, "87.5 °C: chains without end", GREY)
    x, y = f(47, 83)
    words(c, x, y, "points: measured", ONE)
    words(c, x, y - 0.55, "curve: fitted", CRYSTAL)
