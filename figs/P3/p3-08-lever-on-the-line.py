"""P3, Chapter 8, fig:fug-lever. The flat piece at 13.1 degrees as a lever; the number of the text: V = 0.15 L/mol."""

from _p3_08 import HEAT, LIQUID, WORK, bar, boil, dot, grey, page, physics, words

from chb.figlib import FULL, figure


@figure("p3-08-lever-on-the-line", size=(FULL, 2.7), aspect="auto", kind="drawing",
        alt="A level line at 48.6 bar from the liquid at 0.053 L to the gas at 0.293 L for one mole. A pivot stands at 0.150 L. The arm to the liquid is 0.097 long and gives "
            "the share of gas, 0.41. The arm to the gas is 0.143 long and gives the share of liquid, 0.59. A tube beside it shows both.")
def lever(c):
    page(c, FULL, 2.7)
    p, vl, vg = boil(286.25)
    v = 0.15
    x = (vg - v) / (vg - vl)
    assert (round(p, 1), round(vl, 3), round(vg, 3), round(x, 2), round(vg - v, 3), round(v - vl, 3)) == (48.6, 0.053, 0.293, 0.59, 0.143, 0.097)
    f = physics.Frame(c, (0, 0.32), (0, 1), box=(0.6, 1.35, 10.6, 6.0))
    y = 3.55
    c.arrow((0.6, 1.35), (10.9, 1.35), color="ink", width=0.8)
    for t in (0, 0.05, 0.1, 0.15, 0.2, 0.25, 0.3):
        q = f(t, 0)[0]
        c.segment((q, 1.35), (q, 1.24), color="ink", width=0.7)
        c.text((q, 1.0), f"{t:g}", pos="center", gap=0)
    words(c, 5.6, 0.4, "volume of one mole in L")
    a, m, b = (f(q, 0)[0] for q in (vl, v, vg))
    c.segment((a, y), (m, y), color=WORK, width=5.0)
    c.segment((m, y), (b, y), color=HEAT, width=5.0)
    c.path([(m, y - 0.1), (m - 0.38, y - 0.85), (m + 0.38, y - 0.85)], closed=True, fill="#4B5563", color=None)
    for q, col in ((a, WORK), (b, HEAT)):
        c.segment((q, y), (q, 1.35), color="muted", width=0.7, dash="dashed")
        dot(c, (q, y), "ink", 0.12)
    c.segment((m, y - 0.85), (m, 1.35), color="muted", width=0.7, dash="dashed")
    words(c, a, y + 0.55, "liquid")
    words(c, b, y + 0.55, "gas")
    c.arrow((a, 5.0), (m, 5.0), color=WORK, width=1.1, both=True)
    c.arrow((m, 5.0), (b, 5.0), color=HEAT, width=1.1, both=True)
    words(c, (a + m) / 2, 5.4, "$0.097$", WORK)
    words(c, (m + b) / 2, 5.4, "$0.143$", HEAT)
    words(c, (a + m) / 2 - 0.4, 6.1, "share of gas $0.41$", WORK)
    words(c, (m + b) / 2 + 0.3, 6.1, "share of liquid $0.59$", HEAT)
    grey(c, b - 0.9, y - 0.5, "48.6 bar")
    # the tube that belongs to it: the height of a form is its share of the volume
    share = x * vl / v
    bar(c, 12.1, 1.35, 5.6, 0.62, [(share, LIQUID), (1 - share, "white")])
    words(c, 12.1, 0.95, "the tube")
