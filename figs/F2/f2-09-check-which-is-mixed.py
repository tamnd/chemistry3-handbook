"""F2, Chapter 9, fig:tlc-five-lanes. Five lanes on one paper: three single colours and two mixtures."""

from _f2_09 import BLUE, FRONT, GREEN, RED, YELLOW, page, spot, strip

from chb.figlib import WIDE, figure

LANES = ((("Y", 13, YELLOW),), (("B", 36, BLUE),), (("R", 22, RED),), (("Y", 13, YELLOW), ("B", 36, BLUE)), (("R", 22, RED), ("G", 44, GREEN)))


@figure("f2-09-check-which-is-mixed", size=(WIDE, 2.5), kind="apparatus",
        alt="One wide paper with five lanes on a pencil line. Lane 1 has a yellow spot at a quarter of the height of the front. Lane 2 has a blue spot at about two thirds. Lane 3 has a red spot a little below the middle. "
            "Lane 4 has a yellow and a blue spot at the heights of lanes 1 and 2. Lane 5 has the red of lane 3 and a green spot near the front.")
def which_is_mixed(c):
    page(c, WIDE, 2.5)
    k = 0.068
    p = strip(c, (1.6, 0.25), k, w=100, h=80, start=16, front=FRONT)
    for i, lane in enumerate(LANES):
        x = 12 + 19 * i
        c.text(p(x, -7), str(i + 1), gap=0)
        c.segment(p(x - 1.5, 0), p(x + 1.5, 0), color="ink", width=1.8)
        for name, y, colour in lane:
            spot(c, p(x, y), colour, 3.7 * k, 3.1 * k)
            c.text((p(x, y)[0] + 5.2 * k, p(x, y)[1]), name, pos="right", gap=0, size="scriptsize")
    c.text((p(101.5, 0)[0], p(0, FRONT)[1]), "front", pos="right", gap=0, size="footnotesize")
    c.text((p(101.5, 0)[0], p(0, 0)[1]), "start", pos="right", gap=0, size="footnotesize")
