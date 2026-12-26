"""F7, Chapter 13, fig:wlp-maker. One stroke and what four plane groups make of it."""

from _f7_13 import MIRROR, TURN, cell, copies, page, rect, signs

from chb.figlib import FULL, figure

STROKE = [(0.0, 0.0), (0.05, 0.25), (0.2, 0.46), (0.45, 0.55), (0.7, 0.48), (0.84, 0.3), (0.8, 0.12), (0.66, 0.05), (0.52, 0.12), (0.5, 0.26)]


@figure("f7-13-moving-pattern-maker", size=(FULL, 3.1), kind="drawing",
        alt="On the left one bent stroke. On the right four frames in which the moves of the groups p2gg, p4, p4gm and p31m repeat it. The mirror lines, the glide lines and the centres of the turns are drawn.")
def f(c):
    page(c, FULL, 3.1)
    c.path([(0.35 + 1.5 * x, 3.55 + 1.5 * y) for x, y in STROKE], color=TURN, width=3.0)
    c.text((1.15, 3.0), "one stroke", size="small")
    for k, name in enumerate(("p2gg", "p4", "p4gm", "p31m")):
        x, y = 2.55 + 5.45 * (k % 2), 4.25 - 3.85 * (k // 2)
        box, a = (x, y, x + 5.2, y + 3.4), (1.7, 2.0, 2.3, 2.4)[k]
        o = (x + 0.2, y + 0.12)
        signs(c, name, box, a, o, r=0.1, width=0.8)
        for pts, h in copies(name, (box[0] - a, box[1] - a, box[2] + a, box[3] + a), a, shape=STROKE, at=((0.08, 0.1), (0.08, 0.1), (0.1, 0.06), (0.42, 0.05))[k], size=(0.3, 0.3, 0.2, 0.22)[k], origin=o):
            if all(box[0] < u < box[2] and box[1] < v < box[3] for u, v in pts):
                c.path(pts, color=TURN if h > 0 else MIRROR, width=2.0)
        c.path(rect(*box), closed=True, color="ink", width=1.0)
        c.text((x + 2.6, y - 0.24), name, size="small")
