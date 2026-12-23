"""A1, Chapter 8, fig:rdx-dye. Ferroin and diphenylamine sulfonic acid on the curve of iron with cerium. The colours are about real."""

from _a1_08 import CE, FE, STEP, STRUT, curve, graph, page, volts

from chb.figlib import FULL, figure

COLOURS = "real"
H = 2.5
DYES = ((1.147, "ferroin, 1.147 V", (196, 52, 40), (178, 211, 232)), (0.85, "diphenylamine sulfonic acid, 0.85 V", (247, 246, 242), (139, 44, 128)))


def mix(a, b, t):
    return "#" + "".join(f"{round(p + (q - p) * t):02X}" for p, q in zip(a, b, strict=True))


def place(e):
    """The volume at which the flask has the potential e, by halving."""
    lo, hi = 0.01, 60.0
    for _ in range(60):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if volts(m, 50, FE, CE) < e else (lo, m)
    return lo


assert f"{place(0.85):.1f}" == "48.1" and abs(place(1.147) - 50) < 0.001


@figure("a1-08-dye-that-loses-electrons", size=(FULL, H), aspect="auto", kind="graph",
        alt="The curve of iron with cerium from 30 to 60 millilitres. A band from red to pale blue around 1.147 volts crosses the cliff at 50 millilitres. A "
            "second band from colourless to violet around 0.85 volts crosses the curve before the cliff, at 48.1 millilitres.")
def dye(c):
    page(c, FULL, H)
    box = (1.2, 1.15, 8.4, 5.45)
    f = graph(c, (30, 60), (0.7, 1.7), box, "cerium(IV) from the burette, mL", "potential, V", (30, 35, 40, 45, 50, 55, 60), (0.8, 1.0, 1.2, 1.4, 1.6),
              ylabels=["0.8", "1.0", "1.2", "1.4", "1.6"], grid=False)
    n = 24
    for e, _, low, high in DYES:
        for k in range(n):
            a = e - 0.06 + 0.12 * k / n
            t = 1 / (1 + 10 ** ((e - a - 0.0025) / STEP))
            c.polygon([f(30, a), f(60, a), f(60, a + 0.12 / n + 0.0004), f(30, a + 0.12 / n + 0.0004)], fill=mix(low, high, min(1, max(0, 1.2 * t - 0.1))), color=None)
        c.polygon([f(30, e - 0.06), f(60, e - 0.06), f(60, e + 0.06), f(30, e + 0.06)], color="muted", width=0.6)
    xs, ys = curve(50, FE, CE, 60, 30)
    c.path(f.pts(xs, ys), color="white", width=4.2)
    c.path(f.pts(xs, ys), color="ink", width=2.0)
    for e, name, low, high in DYES:
        at = place(e)
        c.circle(f(at, e), 0.1, n=24, fill="ink", color="white", width=0.8)
        y = f(60, e)[1]
        c.text((8.65, y + 0.22), STRUT + (name if e > 1 else "diphenylamine sulfonic"), pos="right")
        c.text((8.65, y - 0.24), STRUT + ("changes at 50.0 mL" if e > 1 else "acid, 0.85 V: at 48.1 mL"), pos="right", color="mutedtext")
        for k, col in enumerate((high, low)):
            c.polygon([(12.72, y + 0.42 - 0.46 * k), (13.3, y + 0.42 - 0.46 * k), (13.3, y + 0.0 - 0.46 * k), (12.72, y + 0.0 - 0.46 * k)], fill=mix(col, col, 0), color="muted", width=0.7)
