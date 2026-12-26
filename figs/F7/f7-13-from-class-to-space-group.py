"""F7, Chapter 13, fig:wlp-three-numbers. The numbers 17, 32 and 230 and what is counted in each."""

from _f7_13 import GLIDE, HEX, STEP, TURN, cloth, page

from chb.figlib import FULL, figure


@figure("f7-13-from-class-to-space-group", size=(FULL, 2.75), kind="drawing",
        alt="Three cards. The first shows a piece of wallpaper and the number 17: kinds of pattern on a plane. The second shows a flat six-sided crystal and the number 32: kinds of shape round one point. The third shows a stack of cells with a screw axis and the number 230: kinds of order in space. An arrow from the third card to the second says: leave out the pushes.")
def f(c):
    page(c, FULL, 2.75)
    for k, (number, first, second) in enumerate((("17", "plane groups", "patterns on a plane"), ("32", "crystal classes", "moves about one point"), ("230", "space groups", "moves through a crystal"))):
        x = 0.12 + 4.5 * k
        c.rounded_rect(x, 0.85, x + 4.2, 6.85, 0.15, color="light", fill="#F8FAFC", width=1.0)
        c.text((x + 2.1, 2.75), number, size="large", color=TURN)
        c.text((x + 2.1, 2.05), first)
        c.text((x + 2.1, 1.4), second, size="small", color="mutedtext")
    cloth(c, "p2gg", (0.75, 3.45, 3.7, 6.35), 1.0, both=(TURN, GLIDE), origin=(0.8, 3.5), size=0.42)
    o, r = (6.72, 5.0), 1.25
    top = [(o[0] + r * p[0], o[1] + 0.35 + 0.42 * r * p[1]) for p in HEX]
    low = [(p[0], p[1] - 0.75) for p in top]
    for i in (2, 3, 4, 5):
        j = (i + 1) % 6
        if i > 1 and i < 5:
            c.path([top[i], top[j], low[j], low[i]], closed=True, color="ink", fill="#DCEBFA", width=1.0)
    c.path(top, closed=True, color="ink", fill="#EFF6FF", width=1.0)
    c.segment((o[0], 3.5), (o[0], low[4][1] - 0.02), color=TURN, width=1.0, dash="dashed")
    c.segment((o[0], o[1] + 0.35), (o[0], 6.5), color=TURN, width=1.0, dash="dashed")
    c.circle((o[0], o[1] + 0.35), 0.07, color=None, fill=TURN)
    x0, y0, s = 10.05, 3.5, 0.82
    for u in range(3):
        for v in range(3):
            p = (x0 + s * u, y0 + s * v)
            c.path([p, (p[0] + s, p[1]), (p[0] + s, p[1] + s), (p[0], p[1] + s)], closed=True, color="muted", fill="white", width=0.8)
            for w, h in ((0.25, 0.2), (0.75, 0.7)):
                c.circle((p[0] + s * w, p[1] + s * h), 0.09, color=None, fill=STEP if w < 0.5 else TURN)
    c.arrow((x0 + 0.25 * s, y0 + 0.2 * s), (x0 + 0.75 * s, y0 + 0.7 * s), color=GLIDE, width=1.8)
    c.path([(11.2, 0.75), (11.2, 0.35), (6.72, 0.35)], color="ink", width=1.0)
    c.arrow((6.72, 0.35), (6.72, 0.8), color="ink", width=1.0)
    c.text((3.9, 0.35), "leave out each push", size="small")
