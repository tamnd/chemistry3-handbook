"""T6, Chapter 8, Section 3. A closed vessel and an open one."""

from _t6 import A, GREY, TUBE, page, says, soft, tint, words
from _t6_08 import FULL, figure

H = 2.9


@figure("t6-08-open-or-closed", size=(FULL, H), kind="drawing",
        alt="Two tubes with the same mixing inside. The upper one is closed: a thin pipe leads in and a thin pipe leads out, with a long arrow for the fast stream, and the path of a molecule passes the mark at the inlet once and wanders only inside. The lower one is open: the tube goes on in full width to both sides, and the path of a molecule passes the mark, comes back over it and passes it again.")
def way(c):
    page(c, FULL, H)
    for k, y in enumerate((5.35, 2.4)):
        xa, xb, h, p = 3.4, 10.4, 0.8, 0.17
        if k == 0:
            side = [(1.0, p), (xa, p), (xa, h), (xb, h), (xb, p), (12.8, p)]
        else:
            side = [(1.0, h), (12.8, h)]
        c.path([(u, y + v) for u, v in side] + [(u, y - v) for u, v in reversed(side)], closed=True, color=None, width=0, fill=tint(TUBE, 0.9))
        for s in (-1, 1):
            c.path([(u, y + s * v) for u, v in side], color=TUBE, width=2.0)
        for x in (xa, xb):
            c.segment((x, y - h - 0.2), (x, y + h + 0.2), color="ink", width=1.0, dash="dashed")
        words(c, (xa + xb) / 2, y + h + 0.32, "closed: nobody comes back" if k == 0 else "open: a molecule can pass the mark twice")
        for x in (4.6, 6.5, 8.4):
            for d in (-1, 1):
                c.arrow((x + 0.9 + 0.08 * d, y + 0.5 * d * -1), (x + 0.9 + 0.6 * d, y + 0.5 * d * -1), color=GREY, width=1.0)
        if k == 0:
            way_ = [(1.2, 0), (2.4, 0), (3.6, 0.0), (4.6, 0.22), (4.0, -0.35), (5.4, -0.1), (6.4, 0.2), (5.9, -0.3), (7.4, 0.1), (8.3, -0.2), (7.9, 0.2), (9.4, 0.12), (10.5, 0), (12.4, 0)]
            c.arrow((0.2, y), (0.95, y), color="ink", width=1.6)
            c.arrow((12.85, y), (13.3, y), color="ink", width=1.6)
        else:
            way_ = [(1.2, 0.3), (2.6, 0.2), (4.2, 0.28), (4.6, 0.05), (3.4, -0.02), (2.5, -0.12), (2.6, -0.35), (4.2, -0.28), (5.6, 0.0), (6.6, 0.2), (6.1, -0.3), (7.6, 0.1), (8.6, -0.15), (8.2, 0.2), (9.6, 0.1), (11.0, -0.1), (12.4, 0.1)]
            c.arrow((0.2, y), (0.95, y), color="ink", width=1.6)
            c.arrow((12.85, y), (13.3, y), color="ink", width=1.6)
        c.path(soft([(u, y + v) for u, v in way_]), color=A, width=1.5, arrow="->")
        c.circle((way_[0][0], y + way_[0][1]), 0.1, fill=A, color=A, width=0.5)
    words(c, 2.2, 6.15, "thin, fast", colour="mutedtext")
    words(c, 11.6, 6.15, "thin, fast", colour="mutedtext")
    says(c, 13.3, 0.35, "drawn, not to scale; one path of a molecule in each")
