"""F2, Chapter 5, fig:mak-rod-and-lip. A slow pour runs back under the lip of a beaker; a rod at the lip leads the stream into the funnel."""

from _f2_05 import DEEP, PUSH, flask, funnel, rod, tilted

from chb.figlib import FULL, figure

LIP = (1.35, 21.0)


@figure("f2-05-rod-and-lip", size=(FULL, 3.3), panels=2, kind="apparatus",
        alt="Two pours from a beaker into a funnel in the neck of a flask. In a there is no rod: the solution turns round the lip, runs down on the outside of the beaker and "
            "drops beside the funnel. In b a glass rod touches the lip, and the stream runs down along the rod to the wall of the funnel.")
def rod_and_lip(a, b):
    for c, words in ((a, "without a rod"), (b, "with a rod")):
        c.view(-7.5, 11.5, 6.2, 26.5)
        c.caption = words
        flask(c, (0, 0), 100, volume=0)
        funnel(c, (0, 13.6), w=2.6, stem=3.4)
    # without a rod: the film on the outside of the wall that lies below
    body = tilted(a, LIP, 56)
    foot = body[1]
    ux, uy = foot[0] - LIP[0], foot[1] - LIP[1]
    n = (ux * ux + uy * uy) ** 0.5
    nx, ny = uy / n, -ux / n                                       # away from the glass, down and to the left
    way = [(LIP[0] + ux * t + nx * (0.22 + 0.06 * (k % 2)), LIP[1] + uy * t + ny * (0.22 + 0.06 * (k % 2))) for k, t in enumerate([0.02, 0.15, 0.3, 0.45, 0.6, 0.72])]
    a.path([(LIP[0] - 0.3, LIP[1] + 0.25), (LIP[0] - 0.42, LIP[1] - 0.15), *way], color=PUSH, width=2.4, smooth=True)
    for dy in (1.0, 2.7, 5.0):
        a.circle((way[-1][0], way[-1][1] - dy), 0.23, fill=PUSH, color=PUSH, width=0.4)
    a.text((way[-1][0] + 0.7, way[-1][1] - 3.6), "lost", pos="right", color=PUSH)
    # with a rod
    low, high = (-1.35, 15.6), (2.35, 25.2)
    tilted(b, LIP, 56)
    rod(b, low, high)
    k = (LIP[1] - 0.1 - low[1]) / (high[1] - low[1])
    s = low[0] + k * (high[0] - low[0])
    b.path([(LIP[0] - 0.1, LIP[1] + 0.05), (s + 0.25, LIP[1] - 0.5), (low[0] + 0.32, low[1] + 0.2), (low[0] + 0.35, low[1] - 0.3), (-0.05, 13.3), (-0.05, 10.4)], color=DEEP, width=2.6)
    b.text((-3.6, 21.4), "the rod", pos="left")
    b.segment((-3.5, 21.4), (0.75, 21.3), color="muted", width=0.5)
    b.text((3.2, 12.2), "a gap for the air", pos="right")
    b.segment((3.1, 12.2), (0.45, 12.2), color="muted", width=0.5)
