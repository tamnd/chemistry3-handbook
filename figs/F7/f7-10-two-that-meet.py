"""F7, Chapter 10, fig:cmb-two-that-meet. A ball with a p cloud along the line, and two p clouds side by side."""

from _f7_10 import FLAT, atom, p_cloud, page, paint, s_cloud

from chb.figlib import FULL, figure


@figure("f7-10-two-that-meet", size=(FULL, 1.75), kind="orbital",
        alt="At the left a p cloud that lies on the line between two atoms, with its plus half toward a round plus cloud. The plus parts lie in each other. At the right two upright p clouds side by side, plus above beside plus above and minus below beside minus below.")
def meet(c):
    page(c, FULL, 1.75)
    v = (*FLAT, 1.4, (2.6, 2.6))
    paint([*p_cloud(c, v, (0, 0, 0), (0, 1, 0), 1.45, opacity=0.75), *s_cloud(c, v, (0, 1.85, 0), 0.75, 1, opacity=0.75), *atom(c, v, (0, 0, 0), lift=9)])
    v = (*FLAT, 1.4, (9.3, 2.6))
    paint([*p_cloud(c, v, (0, 0, 0), (0, 0, 1), 1.3, opacity=0.75, wide=0.4), *p_cloud(c, v, (0, 0.95, 0), (0, 0, 1), 1.3, opacity=0.75, wide=0.4),
           *atom(c, v, (0, 0, 0), lift=9), *atom(c, v, (0, 0.95, 0), lift=9)])
    c.text((3.4, 0.35), "ball and p, along the line", size="small")
    c.text((9.95, 0.35), "p and p, side by side", size="small")
