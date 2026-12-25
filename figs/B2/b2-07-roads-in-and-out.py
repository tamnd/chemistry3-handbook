"""B2, Chapter 7, fig:cit-roads. The circle as a square: roads in, roads out, and the road that fills."""

from _b2_07 import ACCENT, FULL, LABEL, figure, page, polar, road, say

H = 3.2
X, Y, R = 6.73, 3.75, 1.75
OUT = "#B45309"


@figure("b2-07-roads-in-and-out", size=(FULL, H), kind="mechanism",
        alt="A ring with four stations. Two thick arrows bring acetyl groups from sugar and from fat to the top. Thin arrows lead out: from citrate to fat, from 2-oxoglutarate to glutamate and other amino acids, from succinyl coenzyme A to haem, and from oxaloacetate to aspartate and glucose. A dashed arrow from pyruvate comes to oxaloacetate and fills the ring.")
def draw(c):
    page(c, FULL, H)
    st = {"citrate": 55, "2-oxoglutarate": -5, "succinyl−CoA": -65, "oxaloacetate": 150}
    marks = sorted(st.values(), reverse=True)
    for a, b in zip(marks, [*marks[1:], marks[0] - 360], strict=True):
        road(c, X, Y, R, a - 7, b + 8, ACCENT, 3.0)
    for name, a in st.items():
        p = polar(X, Y, R, a)
        c.circle(p, 0.13, fill=ACCENT, color=ACCENT)
        q = polar(X, Y, R - 0.3, a)
        if name == "citrate":
            say(c, q[0] + 0.05, q[1] - 0.12, name, "left")
        elif name == "oxaloacetate":
            say(c, q[0] - 0.05, q[1] - 0.05, name, "right")
        elif name == "2-oxoglutarate":
            say(c, q[0] + 0.05, q[1], name, "left")
        else:
            say(c, q[0] + 0.35, q[1] + 0.42, name, "left")
    top = polar(X, Y, R, 100)
    for x, t in ((3.6, "from sugar"), (8.7, "from fat")):
        c.path([(x, 7.35), (top[0] + (-0.12 if x < X else 0.12), top[1] + 0.2)], color=LABEL, width=3.4, arrow="->")
        say(c, x, 7.65, t, "left" if x < X else "right", LABEL)
    say(c, 6.2, 7.5, "acetyl groups", color=LABEL)
    for a, x, y, t in ((55, 10.3, 5.95, "fat"), (-5, 10.3, 3.6, "glutamate"), (-65, 10.3, 1.0, "haem of blood"), (150, 2.5, 6.0, "aspartate, glucose")):
        p = polar(X, Y, R + 0.2, a)
        c.path([p, (x if x > X else x + 0.1, y)], color=OUT, width=1.2, arrow="->")
        say(c, x + (0.15 if x > X else 0), y, t, "right" if x > X else "left", OUT)
    p = polar(X, Y, R + 0.2, 165)
    c.path([(2.55, 3.2), p], color=ACCENT, width=2.0, dash="dashed", arrow="->")
    say(c, 2.45, 3.35, "pyruvate", "left", ACCENT)
    say(c, 2.45, 2.95, r"and $\mathrm{CO_2}$", "left", ACCENT)
    for k, (ink, w, dash, t) in enumerate(((LABEL, 3.4, "solid", "fuel comes"), (OUT, 1.2, "solid", "building blocks go"), (ACCENT, 2.0, "dashed", "the store is filled"))):
        c.path([(0.4, 1.55 - 0.48 * k), (1.2, 1.55 - 0.48 * k)], color=ink, width=w, dash=dash)
        say(c, 1.35, 1.55 - 0.48 * k, t, "right", "mutedtext")
