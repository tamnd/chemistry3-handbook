"""F3, Chapter 6, fig:prp-sheet. The step method in a spreadsheet for the density of the water in the jug."""

from _f3_06 import EMPTY_JUG, FULL_JUG, MEAN, PIECES, READ, RHO, SPREAD, U_RHO, VOLUME, density

from chb.figlib import FULL, figure, tint

STEPS = (0.29, 0.29, 7.3)
BEST = (FULL_JUG, EMPTY_JUG, VOLUME)
COLUMNS = [list(BEST)] + [[b + (STEPS[i] if i == k else 0) for i, b in enumerate(BEST)] for k in range(3)]
RESULTS = [density(*col) for col in COLUMNS]
SQUARES = [p * p * 1e6 for p in PIECES]
assert [f"{r:.4f}" for r in RESULTS] == ["1.0140", "1.0146", "1.0134", "0.9994"]
assert [f"{q:.1f}" for q in SQUARES] == ["0.3", "0.3", "212.9"]
assert f"{sum(SQUARES) ** 0.5 / 1000:.4f}" == "0.0146" and RHO == 1.014 and abs(U_RHO - 0.0146) < 5e-5


@figure("f3-06-sheet", size=(FULL, 2.7), kind="graph",
        alt="A table. The rows are full jug, empty jug, volume, result, and piece. The columns are u, best, and one column for each input moved by its "
            "u. The moved cells are red. Results 1.0140, 1.0146, 1.0134, 0.9994. Pieces plus 0.0006, minus 0.0006, minus 0.0146. The root of the "
            "squares is 0.0146.")
def sheet(c):
    xs, w, h = (4.0, 5.9, 8.2, 10.8, 13.4), 2.3, 0.72
    head = ("$u$", "best", "full jug moved", "empty jug moved", "volume moved")
    names = ("full jug, g", "empty jug, g", "volume, mL", "result, g/mL", "piece, g/mL")
    for i, (x, t) in enumerate(zip(xs, head, strict=True)):
        c.text((x, 0.75), t, color="muted" if i == 0 else "ink", size="footnotesize")
    for r, name in enumerate(names):
        y = -h * r - (0.12 if r > 2 else 0)
        c.text((0, y), name, pos="right", gap=0)
        if r < 3:
            c.text((xs[0], y), f"{STEPS[r]:g}", color=READ)
        for k in range(4):
            x = xs[k + 1]
            moved = r < 3 and k == r + 1
            if moved or r == 3:
                c.polygon([(x - w / 2 + 0.1, y - 0.31), (x + w / 2 - 0.1, y - 0.31), (x + w / 2 - 0.1, y + 0.31), (x - w / 2 + 0.1, y + 0.31)],
                          color=None, fill=tint(MEAN if moved else READ, 0.75))
            if r < 3:
                c.text((x, y), f"{COLUMNS[k][r]:g}" if not moved else f"{COLUMNS[k][r]:.{1 if r == 2 else 2}f}", color=MEAN if moved else "ink")
            elif r == 3:
                c.text((x, y), f"{RESULTS[k]:.4f}")
            elif k:
                c.text((x, y), f"{PIECES[k - 1]:+.4f}".replace("-", "−"), color=SPREAD)
    c.segment((0, 0.45), (14.6, 0.45), width=0.8)
    c.segment((0, -h * 2.5 - 0.06), (14.6, -h * 2.5 - 0.06), width=0.8)
    c.segment((0, -h * 4.5 - 0.15), (14.6, -h * 4.5 - 0.15), width=0.8)
    c.text((14.55, -h * 5 - 0.25), "root of the sum of the squares: 0.0146 g/mL", pos="left", gap=0, color=SPREAD)
