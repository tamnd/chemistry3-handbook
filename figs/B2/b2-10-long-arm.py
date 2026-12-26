"""B2, Chapter 10, fig:rsp-long-arm. The arm of Complex I that stands in the matrix, from the coordinates of 6ZK9."""

from _b2_10 import ELECTRON, GREY, IRON, Q, SMALL, np, page, say, tint
from _b2_10_space import arm
from chb.figlib import BACK, FULL, figure

H = 3.5


@figure("b2-10-long-arm", size=(FULL, H), kind="structure",
        alt="A grey thread makes a cloud that is longer than it is high. In it a row of groups runs from the left to the lower right: the flavin and "
            "then seven orange clusters, joined by blue lines with the numbers 5.8, 10.7, 10.2, 8.3, 13.3, 9.1 and 10.2. One pale cluster stands "
            "aside behind the flavin, with the number 11.8.")
def draw(c):
    page(c, FULL, H)
    names, pts, groups = arm()
    s, X, Y = 0.057, 5.35, 4.45
    put = lambda q: (X + s * q[0], Y + s * q[1])
    start = 0
    for k in range(1, len(names) + 1):
        if k == len(names) or names[k][0] != names[k - 1][0] or np.linalg.norm(pts[k] - pts[k - 1]) > 4.5:
            if k - start > 1:
                c.path([put(q) for q in pts[start:k]], color=tint(GREY, 0.62), width=0.8, layer=BACK)
            start = k
    mid = {(k[1], str(k[2])): v.mean(0) for k, v in groups.items()}
    fmn = next(v for k, v in groups.items() if k[0] == "FMN").mean(0)
    road = [fmn] + [mid[k] for k in (("1", "501"), ("3", "803"), ("3", "802"), ("3", "801"), ("9", "403"), ("9", "402"), ("6", "201"))]
    aside = mid["2", "300"]
    off = ((0.1, 0.42), (0.2, -0.42), (-0.3, 0.42), (0.18, 0.42), (0.0, 0.42), (0.12, 0.42), (0.18, 0.42))
    c.segment(put(fmn), put(aside), color=GREY, width=1.0, dash="dashed")
    for a, b, t, (u, v) in zip(road[:-1], road[1:], ("5.8", "10.7", "10.2", "8.3", "13.3", "9.1", "10.2"), off, strict=True):
        c.segment(put(a), put(b), color=ELECTRON, width=2.0)
        m = put((a + b) / 2)
        say(c, m[0] + u, m[1] + v, t, color=ELECTRON, size=SMALL)
    for q in road[1:]:
        c.circle(put(q), 0.17, fill=IRON, color="white", width=0.8)
    c.circle(put(aside), 0.17, fill=tint(IRON, 0.6), color=IRON, width=0.9)
    c.circle(put(fmn), 0.21, fill="#CA8A04", color="white", width=0.8)
    m = put(aside)
    say(c, m[0] + 0.05, m[1] - 0.4, "11.8", size=SMALL)
    for q, (u, v), t, pos in ((fmn, (1.0, 8.2), "flavin: NADH gives here", "right"), (road[-1], (9.9, 2.6), "the last cluster:", "right")):
        a = put(q)
        c.segment((u + (1.1 if t[0] == "f" else -0.1), v - (0.22 if t[0] == "f" else 0)), a, width=0.8)
        say(c, u, v, t, pos)
    say(c, 9.9, 2.15, "Q is waiting near it", "right")
    say(c, 9.9, 6.6, "blue: hops in Å,", "right", ELECTRON)
    say(c, 9.9, 6.15, "from edge to edge", "right", ELECTRON)
    c.segment((9.9, 0.75), (9.9 + 50 * s, 0.75), width=1.4)
    say(c, 9.9 + 25 * s, 1.05, "50 Å")
