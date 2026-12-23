"""A1, Chapter 7, fig:edt-trace. The share of calmagite that is still red, for three waters with the same amount of metal."""

from _a1_07 import ANALYTE, BLUE, DYE, INDICATOR, PRODUCT, RED, STRUT, draw, graph, logk, page

from chb.figlib import FULL, figure

COLOURS = "real"
K = {m: 10 ** logk(m, 10) for m in ("Ca", "Mg")}
D = {m: 10 ** DYE[m] for m in ("Ca", "Mg")}
WATERS = (("only calcium", {"Ca": 2.5e-3, "Mg": 0.0}, INDICATOR, "dash dot"), ("1 percent magnesium", {"Ca": 2.475e-3, "Mg": 0.025e-3}, ANALYTE, "solid"),
          ("the lower village", {"Ca": 1.6e-3, "Mg": 0.9e-3}, PRODUCT, "dashed"))


def red(v, water):
    """The share of the dye with a metal after v mL of EDTA with 0.0100 mol/L in 50.00 mL. The dye itself is a trace."""
    t = 50 / (50 + v)
    cy, cm = 0.0100 * v / (50 + v), {m: q * t for m, q in water.items()}
    a, b = -30.0, 0.0
    for _ in range(200):
        y = 10 ** ((a + b) / 2)
        a, b = (a, (a + b) / 2) if y + sum(cm[m] * K[m] * y / (1 + K[m] * y) for m in cm) > cy else ((a + b) / 2, b)
    held = sum(D[m] * cm[m] / (1 + K[m] * y) for m in cm)
    return held / (1 + held)


def volume(share, water):
    a, b = 0.0, 20.0
    for _ in range(60):
        h = (a + b) / 2
        a, b = (h, b) if red(h, water) > share else (a, h)
    return a


assert [f"{volume(q, w[1]):.1f}" for w in WATERS for q in (0.9, 0.5, 0.1)] == ["1.8", "11.1", "12.3", "11.6", "12.5", "12.5", "12.4", "12.5", "12.6"]


def mix(s):
    a, b = (tuple(int(h[i:i + 2], 16) for i in (1, 3, 5)) for h in (BLUE, RED))
    return "#%02X%02X%02X" % tuple(round(p + (q - p) * s) for p, q in zip(a, b, strict=True))


@figure("a1-07-trace-of-magnesium", size=(FULL, 3.3), aspect="auto", kind="graph",
        alt="The share of the red dye against the volume of EDTA from 0 to 15 mL. With only calcium it falls slowly from 0.92 and is one half at 11.1 mL. With one percent of magnesium it stays above 0.9 up to 11.6 mL and is one half at 12.47 mL. "
            "With the water of the lower village it falls at 12.4 to 12.6 mL. Three strips of colour below show the same.")
def trace(c):
    page(c, FULL, 3.3)
    x0, x1 = 3.75, 13.1
    f = graph(c, (0, 15), (0, 1), (x0, 3.7, x1, 7.3), (0, 2.5, 5, 7.5, 10, 12.5, 15), (0, 0.5, 1), x="volume of EDTA in mL", y="share of the dye that is red",
              xl=["0", "2.5", "5", "7.5", "10", "12.5", "15"], yl=["0", "0.5", "1"])
    vs = sorted({k / 10 for k in range(151)} | {11.5 + k / 50 for k in range(76)})
    for k, (name, water, colour, dash) in enumerate(WATERS):
        draw(c, f, [(v, red(v, water)) for v in vs], colour, 2.2, dash)
        y, n = 2.05 - 0.72 * k, 120
        for i in range(n):
            a, b = x0 + (x1 - x0) * i / n, x0 + (x1 - x0) * (i + 1) / n
            c.polygon([(a, y - 0.24), (b + 0.01, y - 0.24), (b + 0.01, y + 0.24), (a, y + 0.24)], fill=mix(red(15 * (i + 0.5) / n, water)), color=None)
        c.text((x0 - 0.2, y), STRUT + name, pos="left", gap=0, color=colour)
