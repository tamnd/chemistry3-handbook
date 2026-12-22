"""F3, Chapter 3, fig:sca-coins-as-causes. A reading as a walk of ten small pushes, up or down by half a step."""

from _f3_03 import MEAN, READ, WAYS, tint

from chb.figlib import FULL, figure

WALKS = (("+-++-+-++-", MEAN, 1.6), ("--+---+-+-", "muted", 0.9), ("+++-++++-+", "muted", 0.9))
X, Y, OUT = 0.62, 0.36, 7.0              # cm for one push, cm for one step, the left end of the bars


def heights(walk):
    h = [0.0]
    for sign in walk:
        h.append(h[-1] + (0.5 if sign == "+" else -0.5))
    return h


ENDS = [heights(w)[-1] for w, _, _ in WALKS]
assert ENDS == [1, -2, 3]


@figure("f3-03-coins-as-causes", size=(FULL, 2.55), kind="drawing",
        alt="Three zigzag lines start at the true value and go up or down by half a step, ten times. They end one step "
            "above, two steps below and three steps above the true value. On the right, bars show how many of the 1024 "
            "ways end at each height: 1 at five steps up, 252 at the true value, 1 at five steps down.")
def coins_as_causes(c):
    c.segment((0, 0), (OUT, 0), color="light", width=0.8)
    for k in range(1, 11):
        c.segment((k * X, -5.3 * Y), (k * X, 5.2 * Y), color="light", width=0.4)
        c.text((k * X, -5.9 * Y), str(k))
    c.text((5.5 * X, -7.2 * Y), "push number")
    for walk, colour, w in reversed(WALKS):
        h = heights(walk)
        c.path([(k * X, v * Y) for k, v in enumerate(h)], color=colour, width=w)
        c.point((10 * X, h[-1] * Y), color=colour, r=2.4)
    c.point((0, 0), color="ink", r=2.2)
    c.text((-0.15, 0), "true value", pos="left", gap=1)
    for heads, n in enumerate(WAYS):
        y = (heads - 5) * Y
        c.polygon([(OUT, y - 0.45 * Y), (OUT + n * 0.012, y - 0.45 * Y), (OUT + n * 0.012, y + 0.45 * Y),
                   (OUT, y + 0.45 * Y)], fill=tint(READ, 0.6), color=READ, width=0.5)
        c.text((OUT + n * 0.012 + 0.08, y), str(n), pos="right", gap=0)
    c.segment((OUT, -5.5 * Y), (OUT, 5.5 * Y), color="ink", width=0.7)
    c.text((OUT + 1.4, -7.2 * Y), "ways that end here")
