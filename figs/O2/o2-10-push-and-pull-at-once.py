"""O2, Chapter 10, fig:dir-push-pull. Chlorine pulls through the sigma bond at all places, and its pair helps under the guest only."""

from _o2 import page
from _o2_10 import IN, OUT, POOR, Ring, arenium, bent, pair, plus, say

from chb.figlib import FULL, figure

H = 2.6


@figure("o2-10-push-and-pull-at-once", size=(FULL, H), aspect="auto", kind="structure",
        alt="Three drawings. Left, chlorobenzene with brown arrows from all six ring atoms toward chlorine. In the middle, the ion with the newcomer at para and the plus under chlorine, with a curved blue arrow from a pair of chlorine to the bond. Right, the drawing that follows: a double bond from the ring to chlorine, and the plus on chlorine.")
def both(c):
    page(c, FULL, H)
    r = Ring(c, 2.1, 3.0, 0.95)
    r.guest(1, "Cl", far=0.85)
    for k in range(1, 7):
        a = r[k] + 0.30 * (r.o - r[k])
        if k == 1:
            c.path([r[1] + (0.17, 0.05), r[1] + (0.17, 0.6)], color=OUT, width=1.6, arrow="->")
        elif k == 4:
            c.path([r.o + (0, -0.45), r.o + (0, 0.45)], color=OUT, width=1.6, arrow="->")
        else:
            d = r[1] + (0.0, 0.1) - a
            c.path([a, a + 0.42 * d], color=OUT, width=1.6, arrow="->")
    say(c, 2.1, 0.9, "the pull: all places are poorer")
    say(c, 2.1, 0.45, "all passes rise", OUT)
    for x, k in ((7.2, 1), (11.1, 3)):
        r = arenium(c, x, 3.0, 4, k, "Cl", 0.75, far=0.95)
        pair(c, r.head, 180, gap=0.25)
        if k == 3:
            plus(c, r.head + (0.36, 0.1), POOR)
            pair(c, r.head, 90, gap=0.23)
        else:
            pair(c, r.head, 90, gap=0.23)
            pair(c, r.head, 0, gap=0.25)
            bent(c, r.head + (0.34, -0.02), (r[1] + r.head) / 2 + (0.07, -0.05), -0.32, IN, 1.1)
    c.path([(8.75, 3.0), (9.5, 3.0)], color="ink", width=0.7, arrow="<->")
    say(c, 9.1, 0.9, "the pair: a help where the plus stands under Cl")
    say(c, 9.1, 0.45, r"only \textit{ortho} and \textit{para} fall again", IN)
