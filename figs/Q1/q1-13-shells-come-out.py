"""Q1, Chapter 13, fig:scf-shells. The radial distribution of argon from one determinant."""
from _q1_13 import FILL, FULL, ONE, SQUARE, TWO, frame, np, page, rows, tint

from chb.figlib import figure


@figure("q1-13-shells-come-out", size=(FULL, 2.7), kind="graph",
        alt="A curve with three hills against the distance from the nucleus of argon. A high narrow hill at 0.06 bohr, a second one at 0.29 bohr and a wide low one at 1.24 bohr. The valleys are at 0.14 and 0.80 bohr. "
            "The areas are coloured and marked with 2.1, 8.2 and 7.7 electrons.")
def argon(c):
    page(c, FULL, 2.7)
    r, d = np.array([[float(v) for v in q.values()] for q in rows("argon.csv")]).T
    top = np.array([i for i in range(1, len(d) - 1) if d[i - 1] < d[i] >= d[i + 1]])
    low = np.array([i for i in range(1, len(d) - 1) if d[i - 1] > d[i] <= d[i + 1]])
    assert [round(v, 2) for v in r[top][:3]] == [0.06, 0.29, 1.24] and [round(v, 2) for v in r[low][:2]] == [0.14, 0.80]
    area = [np.trapezoid(np.r_[0, d[:k + 1]], np.r_[0, r[:k + 1]]) for k in (low[0], low[1], len(r) - 1)]
    assert abs(area[0] - 2.1) < 0.06 and abs(area[1] - 10.3) < 0.06 and abs(area[2] - 18) < 0.05
    peak = float(d.max())
    high = 5 * (int(peak * 1.1 / 5) + 1)
    f = frame(c, (0, 4), (0, high), (1.0, 1.05, 12.1, 6.1))
    keep = r <= 4
    ends = (0, low[0], low[1], int(keep.sum()) - 1)
    for a, b, colour in zip(ends[:-1], ends[1:], (ONE, SQUARE, TWO), strict=True):
        pts = f.pts(r[a:b + 1], d[a:b + 1])
        c.path([f(r[a] if a else 0, 0), *pts, f(r[b], 0)], closed=True, color=None, fill=tint(colour, 0.62), layer=FILL)
        c.path(pts, color=colour, width=1.7)
    f.axes("r", "", "a_0", xticks=(0, 0.5, 1, 1.5, 2, 2.5, 3, 3.5, 4), yticks=range(0, high + 1, 10), over=0.25)
    c.text((0.1, 6.55), "electrons per bohr", pos="right", gap=0, color="muted")
    for k, colour, words, (x, y) in ((top[0], ONE, "first shell, 2.1 electrons", (0.55, 0.93)), (top[1], SQUARE, "second shell, 8.2 electrons", (0.8, 0.72)), (top[2], TWO, "third shell, 7.7 electrons", (1.7, 0.5))):
        c.text(f(x, y * high), words, pos="right", color=colour)
        c.path([f(x, y * high), f(r[k], d[k]) + (0.1, 0.05)], color=colour, width=0.7)
