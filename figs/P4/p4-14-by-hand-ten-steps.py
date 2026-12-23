"""P4, Chapter 14, fig:osc-by-hand. Thirteen steps with a pencil, from (2, 1)."""

from _p4_14 import BRAKE, FULL, GREY, HIDDEN, by_hand, frame, once, page

from chb.figlib import figure

WAY = by_hand(2, 1, 0.5, 13)
assert [f"{x:.2f}" for x, _ in WAY[:6]] == ["2.00", "2.00", "1.50", "0.84", "0.54", "0.45"]
assert f"{WAY[13][0]:.2f} {WAY[13][1]:.2f}" == "2.01 1.03"


@figure("p4-14-by-hand-ten-steps", size=(FULL, 2.9), kind="graph",
        alt="Left, a small table with the steps 0 to 8 and the values of x and y. Right, a map with x and y as axes. Fourteen numbered dots with lines "
            "between them go round against the clock, from (2, 1) up, left, down and back. The last dot lies nearly on the first. A grey smooth "
            "loop runs close to the dots.")
def hand(c):
    page(c, FULL, 2.9)
    x0, top = 0.5, 6.6
    for j, (w, colour) in enumerate((("\\text{step}", "ink"), ("x", HIDDEN), ("y", BRAKE))):
        c.label((x0 + 0.4 + 1.45 * j, top), w, pos="center", color=colour)
    c.segment((x0 - 0.2, top - 0.35), (x0 + 4.0, top - 0.35), width=0.6)
    for i, (x, y) in enumerate(WAY[:9]):
        for j, w in enumerate((str(i), f"{x:.2f}", f"{y:.2f}")):
            c.label((x0 + 0.4 + 1.45 * j, top - 0.75 - 0.62 * i), w, pos="center")
    f = frame(c, (0, 2.5), (0, 2.5), (6.6, 0.95, 12.6, 6.7))
    f.axes("x", "y", "", "", xticks=(0, 1, 2), yticks=(0, 1, 2), over=0.2)
    c.curve(f.pts([r[1] for r in once(2)[0]], [r[2] for r in once(2)[0]]), color=GREY, width=0.9)
    pts = [f(*p) for p in WAY]
    for p, q in zip(pts, pts[1:]):
        c.segment(p, q, color=HIDDEN, width=0.8)
    mid = f(1, 1)
    for i, p in enumerate(pts):
        c.point(p, color=HIDDEN, r=2.2)
        d = ((p[0] - mid[0]) ** 2 + (p[1] - mid[1]) ** 2) ** 0.5
        if i < 13:
            c.text((p[0] + 0.33 * (p[0] - mid[0]) / d, p[1] + 0.33 * (p[1] - mid[1]) / d), str(i), pos="center")
    c.point(mid, color="ink", r=2.2, hollow=True)
    c.text(mid, "rest", pos="right", gap=5)
