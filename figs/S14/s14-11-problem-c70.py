"""S14, Chapter 11, fig:gia-problem-c70. The front half of the ball of 70 atoms, from the side."""

from _s14_11 import View, ball70, page, paint, rings

from chb.figlib import WIDE, figure


@figure("s14-11-problem-c70", size=(WIDE, 2.3), kind="molecule-3d",
        alt="A ball of balls and lines that is a little longer than wide, lying on its side. Only its front half is drawn. Its lines form rings of six, which are empty, and rings of five, which are filled. The rings of five sit towards the two ends, and rings of six run round the middle.")
def problem_c70(c):
    page(c, WIDE, 2.3)
    p, b = ball70()
    p = [(q[2], q[0], q[1]) for q in p]             # the long axis lies level
    v = View(5.4, 2.92, 0.66, az=0, el=14)
    front = {i for i, q in enumerate(p) if v.depth(q) > -0.75}
    keep = sorted(front)
    new = {i: k for k, i in enumerate(keep)}
    five = [tuple(new[i] for i in f) for f in rings(b, 5) if set(f) <= front]
    links = [(new[i], new[j]) for i, j in b if i in front and j in front]
    paint(c, v, [p[i] for i in keep], links, r=0.13, faces=[(f, "#F0B95B") for f in five], most=0.45)
