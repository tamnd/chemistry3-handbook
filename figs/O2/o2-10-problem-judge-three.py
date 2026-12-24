"""O2, Chapter 10, fig:dir-problem-profiles. Three energy curves drawn by three students."""

from _o2 import page
from _o2_10 import CENTRE, say, smooth

from chb.figlib import FULL, figure

H = 1.9
CURVES = (((0.3, 2.0), (1.4, 4.2), (2.2, 3.0), (2.8, 3.4), (3.7, 1.3)), ((0.3, 2.0), (1.2, 3.4), (1.9, 3.0), (2.8, 4.2), (3.7, 1.3)), ((0.3, 2.0), (2.0, 4.2), (3.7, 1.3)))


@figure("o2-10-problem-judge-three", size=(FULL, H), aspect="auto", kind="energy-profile",
        alt="Three energy curves with the same start and the same lower end. Curve 1 has a high hill, a valley and a low hill. Curve 2 has a low hill, a valley and a high hill. Curve 3 has one hill and no valley.")
def judge(c):
    page(c, FULL, H)
    for k, pts in enumerate(CURVES):
        x0 = 0.3 + 4.5 * k
        c.path([(x0, 0.75), (x0, 4.6)], color="ink", width=0.8, arrow="->")
        c.path([(x0, 0.75), (x0 + 4.1, 0.75)], color="ink", width=0.8, arrow="->")
        c.curve(smooth([(x0 + 0.05, 2.0), *((x0 + x, y) for x, y in pts), (x0 + 4.0, 1.3)]), color=CENTRE, width=1.6)
        c.text((x0 + 2.0, 0.35), r"\textbf{" + str(k + 1) + "}", color="ink")
        say(c, x0 + 0.12, 4.6, "energy", pos="right")
