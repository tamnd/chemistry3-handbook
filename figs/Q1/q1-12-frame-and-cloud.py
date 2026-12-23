"""Q1, Chapter 12, fig:huc-frame-and-cloud. The frame of benzene, the six functions on it and the lowest cloud."""

from _q1_12 import BACK, CARBON, FILL, FULL, MAIN, MARK, MINUS, PLUS, corners, dumbbell, flat, lines, math, np, page, ring, sticks, tint

from chb.figlib import figure


def halo(c, at, s, colour, layer):
    t = np.linspace(0, 2 * math.pi, 72)
    big = [flat((1.42 * math.cos(a), 1.42 * math.sin(a)), at, s) for a in t]
    small = [flat((0.55 * math.cos(a), 0.55 * math.sin(a)), at, s) for a in t]
    c.path(big + small[::-1], color=None, fill=tint(colour, 0.6), closed=True, opacity=0.75, layer=layer)
    c.path(big, color=colour, width=0.8, layer=layer)
    c.path(small, color=colour, width=0.8, layer=layer)


@figure("q1-12-frame-and-cloud", size=(FULL, 2.35), kind="orbital",
        alt="Three drawings of a flat ring of six atoms seen from the side. Left, the ring with its six hydrogen atoms: the frame. Middle, a function with a blue "
            "half above and an orange half below at each of the six atoms. Right, a blue ring of cloud above the plane and an orange one below.")
def parts(c):
    page(c, FULL, 2.35)
    s, y = 1.15, 3.35
    xs = (2.35, 6.9, 11.3)
    for x, *words in ((xs[0], "the frame", "36 electrons in the plane"), (xs[1], "six functions", "one electron each"), (xs[2], "the lowest cloud", "two electrons")):
        lines(c, x, 1.0, *words, step=0.45)
    for k, x in enumerate(xs):
        p = [flat(q, (x, y), 1.45 if k == 1 else s) for q in corners(6, start=-75 if k == 1 else -90)]
        if k == 0:
            out = [flat(q, (x, y), s) for q in corners(6, 1.72)]
            for a, b in zip(p, out, strict=True):
                c.segment(a, b, width=1.8, layer=FILL)
            for q in out:
                c.circle(q, 0.13, width=0.8, fill="white", layer=MARK)
        if k == 2:
            halo(c, (x, y - 0.62), s, MINUS, BACK)
        sticks(c, p, ring(6), width=2.0, layer=FILL)
        for q in p:
            c.circle(q, 0.17 if k == 0 else 0.1, color=None, fill=CARBON, layer=MARK if k == 0 else FILL)
        if k == 1:
            for q in sorted(p, key=lambda q: -q[1]):
                dumbbell(c, *q, h=0.78, w=0.27, layer=MAIN)
        if k == 2:
            halo(c, (x, y + 0.62), s, PLUS, MAIN)
    c.arrow((4.55, y), (5.0, y), color="muted")
    c.arrow((9.0, y), (9.4, y), color="muted")
