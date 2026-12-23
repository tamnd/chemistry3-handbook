"""Q1, Chapter 7, fig:gue-turns. A matrix with three rows, turned four times until nothing is left beside the diagonal."""

import math

from _q1_07 import FULL, GREY, INK, KINETIC, SQUARE, STEP, np, page, solve, text, tint

from chb.figlib import figure

H = 2.95


def turn(m, p, q):
    """Turn the blocks p and q until their coupling is zero: the new matrix and the angle in degrees."""
    a = 0.5 * math.atan2(2 * m[p, q], m[p, p] - m[q, q])
    if m[p, p] < m[q, q]:
        a += math.pi / 2 if a < 0 else -math.pi / 2
    r = np.eye(len(m))
    r[p, p] = r[q, q] = math.cos(a)
    r[q, p], r[p, q] = math.sin(a), -math.sin(a)
    return r.T @ m @ r, abs(math.degrees(a))


STAGES, ANGLES = [STEP[:3, :3]], []
for pair in ((0, 1), (1, 2), (0, 2), (0, 1)):
    new, angle = turn(STAGES[-1], *pair)
    STAGES.append(new)
    ANGLES.append(angle)
assert [round(a, 1) for a in ANGLES] == [14.8, 5.8, 0.9, 0.2] or [round(a, 1) for a in ANGLES] == [14.7, 5.8, 0.9, 0.2]
assert np.allclose(np.sort(np.diag(STAGES[-1])), solve(STEP[:3, :3])[0], atol=1e-4) and all(abs(np.trace(m) - 17) < 1e-9 for m in STAGES)


@figure("q1-07-solve-three-by-three", size=(FULL, H), kind="graph",
        alt="Five tables with three rows. At the start 2, 5 and 10 stand on the diagonal and minus 0.849 and minus 0.509 beside it. Four turns empty one marked pair of squares after the other. At the end only 1.774, 5.173 and "
            "10.052 are left on the diagonal.")
def turns(c):
    page(c, FULL, H)
    w, h = 1.2, 0.72
    places = ((0.35, 4.3), (4.95, 4.3), (9.55, 4.3), (2.65, 0.55), (7.25, 0.55))
    marks = ((0, 1), (1, 2), (0, 2), (0, 1), None)
    names = ("at the start", *(f"after turn {i}, by {a:.1f}°" for i, a in enumerate(ANGLES, 1)))
    for m, (x, y), mark, name in zip(STAGES, places, marks, names):
        text(c, x + 1.5 * w, y + 3 * h + 0.3, name, INK)
        for i in range(3):
            for j in range(3):
                v = 0.0 if abs(m[i, j]) < 5e-4 else m[i, j]
                size = min(1.0, max(0.0, (math.log10(abs(v)) + 3) / 4)) if v else 0.0
                p, q = x + j * w, y + (2 - i) * h
                col = tint(SQUARE if i == j else KINETIC, 1 - 0.42 * size) if v else "white"
                c.path([(p, q), (p + w, q), (p + w, q + h), (p, q + h)], closed=True, color=GREY, width=0.5, fill=col, layer=1)
                s = "0" if not v else f"{v:.3f}".replace("-", "−") if abs(v) < 9.99 or abs(v - round(v)) > 1e-9 else f"{v:.0f}"
                if v and abs(v - round(v)) < 1e-9:
                    s = f"{v:.0f}"
                text(c, p + w / 2, q + h / 2, s, INK)
        if mark:
            for i, j in (mark, mark[::-1]):
                p, q = x + j * w, y + (2 - i) * h
                c.path([(p + 0.04, q + 0.04), (p + w - 0.04, q + 0.04), (p + w - 0.04, q + h - 0.04), (p + 0.04, q + h - 0.04)], closed=True, color=INK, width=1.6)
