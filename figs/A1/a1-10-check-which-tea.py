"""A1, Chapter 10, fig:bee-check-tea. Four pairs of glasses with tea of different depths and shares."""

from _a1_10 import STRUT, TEA, W, glass, page, seen

from chb.figlib import FULL, figure

COLOURS = "real"
MM, FLOOR, WIDE = 0.05, 1.35, 1.15
PAIRS = (((0.5, 40), (1.0, 20)), ((0.8, 30), (0.4, 60)), ((0.6, 50), (0.4, 60)), ((0.25, 60), (0.5, 30)))
SUMS = [tuple(round(s * mm, 6) for s, mm in p) for p in PAIRS]
assert SUMS == [(20, 20), (24, 24), (30, 24), (15, 15)]


@figure("a1-10-check-which-tea", size=(FULL, 2.45), aspect="auto", kind="drawing",
        alt="Four pairs of glasses, each with a share and a depth. A: 0.5 at 40 mm and 1 at 20 mm. B: 0.8 at 30 mm and 0.4 at 60 mm. C: 0.6 at 50 mm and 0.4 at 60 mm. "
            "D: 0.25 at 60 mm and 0.5 at 30 mm.")
def which(c):
    page(c, FULL, 2.45)
    for k, pair in enumerate(PAIRS):
        x = 1.75 + 3.33 * k
        for dx, (share, mm) in zip((-0.76, 0.76), pair, strict=True):
            glass(c, x + dx, FLOOR, WIDE, 3.75, mm * MM, seen(TEA, 26, share))
            c.text((x + dx, FLOOR + min(mm * MM / 2, 0.75)), STRUT + f"{share:g}", color="#FFFFFF" if share >= 1 else "ink")
            c.text((x + dx, 0.85), STRUT + f"{mm} mm")
        c.text((x, 5.75), STRUT + "ABCD"[k])
        c.text((x, 0.3), STRUT + "share and depth" if k == 0 else "", color="mutedtext")
