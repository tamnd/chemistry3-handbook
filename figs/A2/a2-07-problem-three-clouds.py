"""A2, Chapter 7, fig:shi-problem-clouds. Three clouds and three signals to join."""

from _a2_07 import FULL, PROTON, WIDE, Sheet, figure, page, proton_in_cloud, tag


@figure("a2-07-problem-three-clouds", size=(FULL, 2.6), aspect="auto", kind="particles",
        alt="Above, three protons in clouds: cloud 1 of middle thickness, cloud 2 thick and dark, cloud 3 thin and pale. Below, an axis "
            "from 4 to 0 ppm with signal A at 3.0, B at 2.36 and C at 0.22.")
def clouds(c):
    page(c, FULL, 2.6)
    for k, thick in enumerate((0.55, 1.0, 0.2)):
        x = 2.4 + 4.35 * k
        proton_in_cloud(c, x, 5.2, 1.1, thick)
        tag(c, x - 1.45, 6.0, str(k + 1), colour="ink")
    s = Sheet(c, (0.6, WIDE - 0.6, 1.1, 3.3), 4, 0, "proton", range(5), "shift in ppm", mark=False)
    for v, word in ((3.0, "A"), (2.36, "B"), (0.22, "C")):
        s.bar(v, 0.6, colour=PROTON, width=2.4)
        tag(c, s.x(v), s.y(0.6) + 0.36, word)
