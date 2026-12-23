"""Q1, Chapter 12, fig:huc-turn-the-polygon. Three settings of interactive/turn-the-polygon: rings of four, five and seven."""

from _q1_12 import BACK, FULL, MARK, POTENTIAL, corners, levels, lines, np, num, page, ring, solve, sticks, tint

from chb.figlib import figure

VALUES = {4: (2, 0, 0, -2), 5: (2, 0.618, 0.618, -1.618, -1.618), 7: (2, 1.247, 1.247, -0.445, -0.445, -1.802, -1.802)}


@figure("q1-12-turn-the-polygon", size=(FULL, 2.2), kind="drawing",
        alt="Three circles, each with a polygon that stands on one corner and its levels at the right. Ring of four: 2, 0 twice, minus 2. Ring of five: 2, 0.618 "
            "twice, minus 1.618 twice. Ring of seven: 2, 1.247 twice, minus 0.445 twice, minus 1.802 twice.")
def three(c):
    page(c, FULL, 2.2)
    s = 0.66
    for i, (n, values) in enumerate(VALUES.items()):
        at = ((1.45, 5.65, 10.15)[i], 3.3)
        x, _ = solve(n, ring(n))
        assert np.allclose(x, values, atol=0.0006)
        c.circle(at, 2 * s, color=POTENTIAL, width=1.0, fill=tint(POTENTIAL, 0.94), layer=BACK)
        p = corners(n, 2 * s, at)
        sticks(c, p, ring(n), width=1.5)
        for q in p:
            c.circle(q, 0.07, color=None, fill=POTENTIAL, layer=MARK)
            c.segment((q[0] + 0.1, q[1]), (at[0] + 1.42, q[1]), color=POTENTIAL, width=0.5, dash="dotted", layer=BACK)
        c.segment((at[0] - 1.4, at[1]), (at[0] + 2.2, at[1]), color="muted", width=0.6, dash="dashed", layer=BACK)
        levels(c, at[0] + 1.85, at[1], s, x, 0, w=0.36, gap=0.1, names=lambda v: num(v) if abs(v) > 1e-9 else r"\alpha")
        lines(c, at[0] + 0.4, 0.85, f"ring of {['four', 'five', '', 'seven'][n - 4]}")
