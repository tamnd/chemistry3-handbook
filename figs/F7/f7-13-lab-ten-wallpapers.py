"""F7, Chapter 13, fig:wlp-lab. One row of the sheet, filled for a brick wall, and the three ways to move the thin paper."""

from _f7_13 import MIRROR, STEP, TURN, cut, floor, page, rect

from chb.figlib import FULL, figure


@figure("f7-13-lab-ten-wallpapers", size=(FULL, 2.95), kind="drawing",
        alt="Three pictures of a brick wall with thin paper over it: slid by one step, turned by half a round, and turned over like a page. Below is one row of the sheet: where, garden wall; step, one brick; lattice, centred; largest turn, 2; mirror, yes; glide, yes; name, c 2 m m.")
def f(c):
    page(c, FULL, 2.95)
    for k, words in enumerate(("slide", "turn", "turn over")):
        x = 0.15 + 4.48 * k
        box = (x, 3.45, x + 4.2, 6.85)
        floor(c, "bricks", box, 1.05, origin=(x + 0.2, 3.6), ground="#EEF1F5", width=0.5)
        c.path(cut(rect(x + 0.75, 3.85, x + 3.45, 6.45), box), closed=True, color="muted", fill="white", opacity=0.55, width=0.8)
        m = (x + 2.1, 5.15)
        if k == 0:
            c.arrow((m[0] - 0.52, m[1]), (m[0] + 0.53, m[1]), color=STEP, width=2.4)
        elif k == 1:
            c.arc(m, 0.62, 20, 200, color=TURN, width=2.2)
            c.path([(m[0] - 0.75, m[1] - 0.16), (m[0] - 0.44, m[1] - 0.24), (m[0] - 0.56, m[1] - 0.5)], closed=True, color=None, fill=TURN)
            c.circle(m, 0.08, color=None, fill=TURN)
        else:
            c.segment((m[0], 3.6), (m[0], 6.7), color=MIRROR, width=1.6, dash="dashed")
            c.arrow((m[0] - 0.8, m[1]), (m[0] + 0.8, m[1]), color=MIRROR, width=2.0)
        c.text((m[0], 3.08), words, size="small")
    x = 0.15
    for head, words, w in (("where", "garden wall", 2.45), ("step", "one brick", 2.1), ("lattice", "centred", 1.8), ("largest turn", "2", 2.35), ("mirror", "yes", 1.45), ("glide", "yes", 1.35), ("name", "c2mm", 1.66)):
        c.path(rect(x, 1.35, x + w, 2.15), closed=True, color="ink", fill="#EEF2F7", width=0.8)
        c.path(rect(x, 0.35, x + w, 1.35), closed=True, color="ink", fill="white", width=0.8)
        c.text((x + w / 2, 1.75), head, size="small")
        c.text((x + w / 2, 0.85), words, size="small", color=TURN)
        x += w
