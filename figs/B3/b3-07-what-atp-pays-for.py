"""B3, Chapter 7, fig:rnp-atp. The Gibbs energy of the RNA with the machine along the way of one intron. A sketch: only the falls and the flat steps are meant."""

from _b3 import EDGE, page
from _b3_01 import words
from _b3_07 import BRANCH
from chb.figlib import FULL, figure

# (name, level, needs ATP before it)
STATES = (("parts meet", 6.2, False), ("U1 out", 5.3, True), ("U4 out", 4.3, True), ("step 1", 4.2, False), ("shift", 3.2, True), ("step 2", 3.1, False), ("message", 2.1, True), ("all apart", 1.1, True))


@figure("b3-07-what-atp-pays-for", size=(FULL, 3.1), aspect="auto", kind="graph",
        alt="A stair that goes down from left to right in eight levels. Five of the falls are marked with ATP. The two steps of the chemistry are two low humps with nearly the same level before and after.")
def what_atp_pays_for(c):
    page(c, FULL, 3.1)
    c.arrow((0.6, 0.75), (0.6, 7.5), color=EDGE, width=1.0)
    c.arrow((0.6, 0.75), (13.3, 0.75), color=EDGE, width=1.0)
    words(c, 0.8, 7.45, "Gibbs energy", "right")
    words(c, 13.2, 0.38, "the way of one intron", "left")
    w = 1.52
    for k, (name, v, atp) in enumerate(STATES):
        x = 0.9 + w * k
        c.segment((x, v), (x + 1.15, v), color="ink", width=2.2)
        words(c, x + (0.78 if atp and k > 5 else 0.62), v + 0.3, name, colour=BRANCH if name.startswith("step") else "ink")
        if k:
            u = STATES[k - 1][1]
            a, b = (x - w + 1.15, u), (x, v)
            if atp:
                c.segment(a, b, color="#0F6868", width=1.4, dash="dashed")
                words(c, x - 0.6, v + 0.35, "ATP", colour="#0F6868")
            else:
                pts = [(a[0] + (b[0] - a[0]) * j / 20, u + (v - u) * j / 20 + 1.0 * (1 - (j / 10 - 1) ** 2) ** 2) for j in range(21)]
                c.path(pts, color=BRANCH, width=1.8)
