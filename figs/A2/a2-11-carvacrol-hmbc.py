"""A2, Chapter 11, fig:noe-hmbc. The column of the CH3 group in the measured HMBC map of carvacrol, along the carbon axis."""

from _a2_11 import CARBON, FULL, GREY, HMBC, Sheet, figure, np, page, rows, tint, words

LETTERS = {"A": 153.56, "B": 148.44, "C": 130.81, "D": 120.82, "E": 118.77, "F": 112.97}


@figure("a2-11-carvacrol-hmbc", size=(FULL, 2.9), aspect="auto", kind="spectrum",
        alt="The column under the CH3 line f of the measured HMBC map, from 160 to 105 ppm. Three tall spots at A, 153.6 ppm, C, 130.8, and "
            "D, 120.8, with the heights 7339, 8120 and 8130. Two low ones at B, 148.4, and F, 113.0, with 498 and 344. Below the strip the same "
            "column as a curve.")
def strip_of_f(c):
    page(c, FULL, 2.9)
    axis = rows("axes.csv")[0]
    cells = [(int(r["row"]), int(r["column"]), float(r["height"])) for r in rows("cells-hmbc.csv")]
    ppm = lambda r: float(axis["first_row_ppm"]) - float(axis["step_down_ppm"]) * r
    across = lambda n: float(axis["first_column_ppm"]) - float(axis["step_across_ppm"]) * n
    near = [(ppm(r), across(n), h) for r, n, h in cells if abs(across(n) - 2.210) < 0.06]
    left, right = 160, 105
    s = Sheet(c, (1.6, 13.15, 1.25, 5.2), left, right, "carbon", range(160, 104, -10), "shift of the carbon in ppm", GREY, mark=False)
    lo, hi = 5.75, 6.75                                                  # the strip of the map, the proton shift runs up
    c.polygon([(1.6, lo), (13.15, lo), (13.15, hi), (1.6, hi)], color="ink", width=0.7, fill="white")
    up = lambda v: lo + (v - 2.150) / 0.12 * (hi - lo)
    rs, cs = sorted({p for p, _, _ in near}), sorted({q for _, q, _ in near})
    z = {(p, q): h for p, q, h in near}
    column = {}
    for p in rs:
        column[p] = max(z.get((p, q), 0) for q in cs)
    for p, q, h in near:                                                 # each cell as a small field, darker with its height
        if h > 150 and right < p < left:
            t = min(1.0, (np.log10(h) - 2.1) / 1.7)
            w, k = abs(s.x(1) - s.x(1 + float(axis["step_down_ppm"]))) / 2 * 1.05, float(axis["step_across_ppm"]) / 0.12 * (hi - lo) / 2 * 1.05
            x, y = s.x(p), up(q)
            if lo + k < y < hi - k:
                c.polygon([(x - w, y - k), (x + w, y - k), (x + w, y + k), (x - w, y + k)], color=None, fill=tint(HMBC, 0.85 - 0.85 * t))
    words(c, 0.75, 6.25, "map")
    words(c, 0.75, 3.2, "height")
    most = max(h for _, _, h in near)
    grid = np.arange(int((float(axis["first_row_ppm"]) - left) / float(axis["step_down_ppm"])), int((float(axis["first_row_ppm"]) - right) / float(axis["step_down_ppm"])))
    c.path([(s.x(ppm(r)), s.y(0.74 * column.get(next((p for p in (ppm(r),) if p in column), None), 0) / most)) for r in grid if right <= ppm(r) <= left],
           color=HMBC, width=1.0)
    for name, v in LETTERS.items():
        high = next((int(r["height"]) for r in rows("spots.csv") if r["spot"] == f"f {name}"), 0)
        words(c, s.x(v) + {"D": -0.18, "E": 0.18}.get(name, 0), hi + 0.3, name, colour=CARBON)
        if high > 300:
            words(c, s.x(v), s.y(0.74 * high / most) + 0.28, str(high), colour="ink")
