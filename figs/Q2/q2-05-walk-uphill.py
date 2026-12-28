"""Q2, Chapter 5, fig:sad-walk. Three walks uphill on the test surface; the still twin of interactive/walk-uphill."""
from _q2_05 import FULL, HF, HIGH, LOW, PASS, STRUT, VALLEYS, climb, figure, height, land, lines, np, num, page, track


@figure("q2-05-walk-uphill", size=(FULL, 3.6), kind="graph",
        alt="The map of the test surface with three walks. A violet walk of 13 steps begins at (−0.70, 1.20), goes round and ends on the high pass. An orange walk of 11 steps begins at (0.50, 0.00) and ends on the low pass. A grey walk begins at (−0.50, 1.50), goes to the outer wall at the left and steps to and fro there.")
def chart(c):
    page(c, FULL, 3.6)
    f = land(c, (-2.25, 1.2), (-0.3, 2.4), (1.2, 0.9, 11.55, 9.0), xticks=(-2, -1.5, -1, -0.5, 0, 0.5, 1), yticks=(0, 0.5, 1, 1.5, 2), aside=0.75)
    for start, color, n in (((-0.5, 1.5), HF, None), ((-0.7, 1.2), PASS, 13), ((0.5, 0.0), "#C2410C", 11)):
        path, ok = climb(start)
        assert ok == (n is not None) and (n is None or len(path) - 1 == n)
        if n == 13:
            assert num(max(height(*p) for p in path), 1) == "−33.9"
        track(c, f, path if ok else path[:60], color, width=1.6, r=1.7)
    for q, w, d in ((HIGH, "high pass", (0.2, 0.05)), (LOW, "low pass", (0.65, 0.4))):
        c.point(f(*q), color="ink", r=3.0)
        c.text(f(*q) + d, STRUT + w, pos="right", gap=0, halo=True)
    for p in VALLEYS.values():
        c.point(f(*p), color="ink", r=2.6, hollow=True)
    c.text(f(-0.7, 1.2) + (0.25, -0.2), STRUT + "13 steps", pos="right", gap=0, color=PASS, halo=True)
    c.text(f(0.5, 0.0) + (0.0, -0.4), STRUT + "11 steps", gap=0, color="#C2410C", halo=True)
    c.text(f(-1.95, 1.75), STRUT + "never", gap=0, color=HF, halo=True)
    lines(c, 11.75, 7.6, "black dot:", "a start or", "a pass", pos="right", color="muted")
    lines(c, 11.75, 5.9, "ring:", "a valley", pos="right", color="muted")
    assert np.hypot(*(np.array(HIGH) - LOW)) > 1
