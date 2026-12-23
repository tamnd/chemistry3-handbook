"""E1, Chapter 12, fig:pil-same-curve. Data: data/E1/paracetamol-tablets (Marisa and others 2024), and the means and spreads of Davit and others 2009."""

from _e1 import page
from _e1_12 import ACTIVE, BAND, rows, tint, words

from chb.figlib import BACK, FULL, figure
from chb.figlib import physics as ph

ROWS = rows("data/E1/paracetamol-tablets/extract/tablets.csv")
MIN = (0, 15, 30, 45, 60, 75, 90, 120)
CURVES = {r["tablet"]: [0.0] + [float(r[f"dissolved_{m}_min_percent"]) for m in MIN[1:]] for r in ROWS}
assert len(CURVES) == 6 and 96 <= min(v[2] for v in CURVES.values()) and min(v[1] for v in CURVES.values()) == 61.4
RATIOS = (("area", 1.00, 0.04), ("top", 1.00, 0.06))            # generic divided by first product, 2,070 studies
assert all(0.8 < m - s and m + s < 1.25 for _, m, s in RATIOS)


@figure("e1-12-same-substance-same-curve", size=(FULL, 2.4), kind="graph",
        alt="Left: six lines of the dissolved share against time. After 15 minutes they lie between 61 and 98 percent, after 30 minutes all lie over 96 percent. Right: a scale of the ratio from 0.7 "
            "to 1.3 with a tinted band from 0.80 to 1.25. Two short bars, for the area and for the top, stand at 1.00 in its middle.")
def same(c):
    page(c, FULL, 2.4)
    f = ph.Frame(c, (0, 120), (0, 100), box=(0.95, 1.0, 6.0, 5.2))
    f.axes("", "", "", "", xticks=(0, 30, 60, 90, 120), yticks=(0, 50, 100), over=(0.12, 0.12))
    for k, (name, ys) in enumerate(CURVES.items()):
        c.path(f.pts(MIN, ys), color=ACTIVE if name in "AB" else "muted", width=1.2)
        for m, y in zip(MIN[1:], ys[1:], strict=True):
            c.point(f(m, y), color=ACTIVE if name in "AB" else "muted", r=1.5)
    c.text(f(18, 62), "two kinds are slower", pos="right", gap=0, halo=True, color=ACTIVE)
    c.text(f(18, 53), "in the first 15 minutes", pos="right", gap=0, halo=True, color=ACTIVE)
    c.text((6.1, 0.3), "minutes in warm water", pos="left", gap=0)
    c.text((0.1, 5.7), "dissolved (percent)", pos="right", gap=0)
    x0, x1 = 8.6, 13.1
    def at(v):
        return x0 + (x1 - x0) * (v - 0.7) / 0.6
    c.path([(at(0.8), 1.0), (at(1.25), 1.0), (at(1.25), 4.6), (at(0.8), 4.6)], closed=True, color=None, fill=tint(BAND, 0.82), layer=BACK)
    c.segment((x0, 1.0), (x1 + 0.05, 1.0), color="ink", width=0.8)
    c.segment((at(1), 1.0), (at(1), 4.6), color="muted", width=0.7, dash="dashed")
    for v, t in ((0.8, "0.80"), (1.0, "1.00"), (1.25, "1.25")):
        c.segment((at(v), 0.92), (at(v), 1.08), color="ink", width=0.8)
        c.text((at(v), 0.68), t, pos="center")
    for (t, m, s), y in zip(RATIOS, (3.6, 2.2), strict=True):
        c.segment((at(m - s), y), (at(m + s), y), color=ACTIVE, width=2.4)
        c.point((at(m), y), color=ACTIVE, r=3)
        words(c, 8.45, y, t, pos="left")
    words(c, 13.2, 0.25, "generic / first product", pos="left")
    words(c, at(1.025), 5.0, "limits of the rule", color=BAND)
    c.text((7.4, 5.7), "in the blood of people", pos="right", gap=0)
