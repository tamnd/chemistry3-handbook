"""Q2, Chapter 11, fig:chg-five-cuts. The five rules as five small pictures of the same cloud."""

from _q2_11 import (BACK, FIELD, FULL, GREY, HYBRID, LOW, MARK, RULES, RULE_HUE, RULE_NAME, SMALL, atoms, cos, finer, np, oxygen, page,
                    plane, radians, rings, sin, spots, tint, true_minus, words)

from chb.figlib import figure


@figure("q2-11-one-cloud-five-cuts", size=(FULL, 2.35), kind="graph",
        alt="Five small pictures of the cloud of methanol. Two with circles for functions, whose common part is cut in halves or taken away before the count. One with a small circle in "
            "each atom. One with a soft border. One with dots all round the cloud. Under each the name of the rule and the charge of oxygen.")
def fig(c):
    page(c, FULL, 2.35)
    x, y, g = plane()
    x, y, g = finer(x, y, np.log2(g))
    w = {s: p for s, p in atoms("methanol") if s != "H"}
    o = w["O"][0]
    scale = 0.5
    say = {"Mulliken": "in halves", "Loewdin": "made square", "intrinsic": "few functions", "Hirshfeld": "parts of space", "field": "from outside"}
    for i, r in enumerate(RULES):
        cx, cy = 1.35 + 2.68 * i, 3.55
        at = (cx - scale * o / 2, cy)
        q = lambda u, v, at=at: (at[0] + scale * u, at[1] + scale * v)  # noqa: E731
        light = r in ("Mulliken", "Loewdin", "intrinsic")
        for n, k in ((-9, 0.92), (-5, 0.84), (-2, 0.74)):
            spots(c, x, y, g - n, tint(GREY if light else HYBRID, k), at, scale, layer=BACK)
        if r == "Mulliken":
            for u, color in ((0, HYBRID), (o, LOW)):
                c.circle(q(u, 0), scale * 1.15, color=color, width=1.2, fill=tint(color, 0.6), opacity=0.55)
            c.segment(q(o / 2, -1.2), q(o / 2, 1.2), width=1.1)
        elif r == "Loewdin":
            for sign, u, color in ((-1, 0, HYBRID), (1, o, LOW)):
                arc = [q(u + sign * 1.15 * cos(radians(t)), 1.15 * sin(radians(t))) for t in range(-125, 126, 5) if sign * (u + sign * 1.15 * cos(radians(t)) - o / 2) > 0.02]
                c.path(arc, closed=True, color=color, width=1.2, fill=tint(color, 0.6), opacity=0.6)
        elif r == "intrinsic":
            for u, color in ((0, HYBRID), (o, LOW)):
                c.circle(q(u, 0), scale * 0.55, color=color, width=1.2, fill=tint(color, 0.45), opacity=0.8)
        elif r == "Hirshfeld":
            for k in range(9):
                u = o / 2 - 0.1 + 0.1 * (k - 4)
                c.segment(q(u, -1.5), q(u, 1.5), color=FIELD, width=0.5 + 1.1 * (1 - abs(k - 4) / 4.5), opacity=0.35 + 0.6 * (1 - abs(k - 4) / 4.5))
        else:
            ring = max(rings(x, y, g, -9), key=len)
            long = np.r_[0, np.cumsum(np.hypot(*np.diff(ring, axis=0).T))]
            for t in np.arange(0, long[-1] - 0.2, long[-1] / 26):
                u, v = (1.22 * (float(np.interp(t, long, ring[:, m])) - z) + z for m, z in ((0, o / 2), (1, 0)))
                c.circle(q(u, v), 0.045, color=None, fill=RULE_HUE[r], layer=MARK)
        for u in (0, o):
            c.circle(q(u, 0), 0.05, color=None, fill="ink", layer=MARK)
        words(c, cx, 1.65, RULE_NAME[r], color=RULE_HUE[r])
        words(c, cx, 1.15, say[r], size=SMALL)
        words(c, cx, 0.5, true_minus(oxygen("methanol", r)) + r" $e$")
