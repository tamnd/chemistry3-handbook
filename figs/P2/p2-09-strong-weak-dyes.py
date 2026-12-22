"""P2, Chapter 9, fig:buf-strong-weak-dyes. Two acids of the same amount, and the ranges of three dyes."""

from _p2_09 import KA, titrate

from chb.figlib import FULL, figure, tint
from chb.figlib import physics as pl

COLOURS = "real"
# pubchem2026: methyl red 4.2 to 6.2, bromothymol blue 6.0 to 7.6, phenolphthalein 8.2 to 9.8 (Ullmann)
DYES = (("\\mathrm{methyl\\ red}", 4.2, 6.2, "#C4203A", "#E0C23C"), ("\\mathrm{bromothymol\\ blue}", 6.0, 7.6, "#E0C23C", "#2F6DB5"),
        ("\\mathrm{phenolphthalein}", 8.2, 9.8, "#FFFFFF", "#D6448F"))


def volume_at(ph, ks):
    """The volume of base (mL) at which the flask has this pH."""
    lo, hi = 0.0, 60.0
    for _ in range(60):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if titrate(mid, ks) < ph else (lo, mid)
    return lo


WEAK = [[volume_at(p, (KA,)) for p in d[1:3]] for d in DYES]
STRONG = [[volume_at(p, ()) for p in d[1:3]] for d in DYES]
assert [[round(v, 2) for v in w] for w in WEAK] == [[5.38, 24.12], [23.64, 24.96], [24.99, 25.03]], WEAK
assert all(24.965 < v < 25.035 for w in STRONG for v in w), STRONG


@figure("p2-09-strong-weak-dyes", size=(FULL, 3.3), kind="graph", aspect="auto",
        alt="Two titration curves for 25 mL of an acid with 0.10 mol/L. Hydrochloric acid starts at pH 1, stays below 2.3 up "
            "to 22 mL and jumps from 4 to 10 at 25.0 mL. Ethanoic acid starts at 2.88 and jumps from 7.5 to 10 at the same "
            "25.0 mL. Three bands show where the dyes change: methyl red from 4.2 to 6.2, bromothymol blue from 6.0 to 7.6 "
            "and phenolphthalein from 8.2 to 9.8. The curve of ethanoic acid crosses the band of methyl red slowly, "
            "between 5 and 24 mL.")
def strong_weak_dyes(c):
    pl.plot_frame(c, 0, 40, 0, 14, x="\\mathrm{NaOH\\ added}", y="\\mathrm{pH}", xunit="mL", xticks=(0, 10, 20, 25, 30, 40),
                  yticks=range(0, 15, 2))
    for k, (name, lo, hi, acid, base) in enumerate(DYES):
        c.path([(0, lo), (40, lo), (40, hi), (0, hi)], closed=True, color=None, fill="#EEF0F3")
        for y in (lo, hi):                              # a line at each border, because two bands overlap
            c.path([(0, y), (40, y)], color="muted", width=0.5)
        x0 = 41.0 + (1.6 if k == 1 else 0)
        for n in range(24):                             # the dye goes over from one colour to the other
            y0 = lo + (hi - lo) * n / 24                # up to the top, so that no gap shows between two stripes
            c.path([(x0, y0), (x0 + 1.3, y0), (x0 + 1.3, hi), (x0, hi)], closed=True, color=None, fill=mix(acid, base, n / 23))
        c.path([(x0, lo), (x0 + 1.3, lo), (x0 + 1.3, hi), (x0, hi)], closed=True, width=0.7)
        c.label((44.2, (lo + hi) / 2), name, pos="right", tick=True, gap=1)
    grid = [k / 10 for k in range(240)] + [24 + k / 200 for k in range(400)] + [26 + k / 10 for k in range(141)]
    c.curve([(v, titrate(v, ())) for v in grid], color="ink", width=1.4, dash="dashed")
    c.curve([(v, titrate(v, (KA,))) for v in grid], color="accent", width=1.8)
    c.label((12, titrate(12, ())), "\\mathrm{HCl}", pos="below", tick=True, gap=5)
    c.label((3, titrate(3, (KA,))), "\\mathrm{CH_3COOH}", pos="below right", tick=True, gap=4)


def mix(a, b, t):
    """A colour between two colours."""
    p, q = ([int(s[k:k + 2], 16) for k in (1, 3, 5)] for s in (a, b))
    return "#" + "".join(f"{round(x + (y - x) * t):02X}" for x, y in zip(p, q, strict=True))
