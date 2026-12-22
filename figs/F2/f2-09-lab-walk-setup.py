"""F2, Chapter 9, fig:tlc-lab-walk-setup. The strip, the cup, and what is measured."""

from _f2_09 import BLUE, GREEN, WATER, YELLOW, glass, page, strip

from chb.figlib import FULL, figure


@figure("f2-09-lab-walk-setup", size=(FULL, 3.1), kind="apparatus",
        alt="Three drawings. (a) A strip of filter paper, 100 by 20 millimetres, with a fold 15 millimetres from the top and a pencil line 20 millimetres above the lower end; a green spot sits on the line. "
            "(b) The strip hangs over a pencil that lies on a plastic cup. Its end is half a centimetre above the floor, in water one centimetre deep. (c) The strip after the run, with three arrows from the start line: to the yellow, to the blue and to the front.")
def lab_walk_setup(c):
    page(c, FULL, 3.1)
    k, y0 = 0.058, 0.95

    def arrows(x, a, b, words, pos="left"):
        c.segment((x, a), (x, b), color="muted", width=0.8, arrow="<->")
        c.text((x + (-0.1 if pos == "left" else 0.1), (a + b) / 2), words, pos=pos, gap=0, size="footnotesize")

    p = strip(c, (1.75, y0), k, h=100, start=20, spots=[(10, 0, GREEN, 2.0)], mark=False)
    c.segment(p(0, 65), p(20, 65), color="muted", width=0.9, dash="dashed")
    arrows(1.55, p(0, -20)[1], p(0, 0)[1], "20 mm")
    arrows(1.55, p(0, 0)[1], p(0, 65)[1], "65 mm")
    arrows(1.55, p(0, 65)[1], p(0, 80)[1], "15 mm")
    c.text((p(20, 65)[0] + 0.1, p(0, 65)[1]), "fold", pos="right", gap=0, size="footnotesize")
    c.text((p(20, 0)[0] + 0.1, p(0, 0)[1]), "pencil", pos="right", gap=0, size="footnotesize")
    c.text((2.33, 0.2), "(a) before", gap=0, size="small")

    x = 6.6
    glass(c, x, y0 - 0.29, 3.2, 0.29 + 85 * k, water=0.58)
    q = strip(c, (x - 10 * k, y0), k, h=85, start=20, front=14, spots=[(10, 1, GREEN, 2.4)], mark=False)
    top = q(0, 65)[1]
    c.segment((x - 2.1, top), (x + 2.1, top), color="#C08A3E", width=5.0)
    c.text((x - 2.0, top + 0.32), "a pencil", pos="right", gap=0, size="footnotesize")
    c.segment((x + 0.85, y0 + 0.02), (x + 2.0, y0 + 0.5), color="muted", width=0.6)
    c.text((x + 2.05, y0 + 0.5), "water", pos="right", gap=0, size="footnotesize", color=WATER)
    c.text((x, 0.2), "(b) in the cup", gap=0, size="small")

    r = strip(c, (10.2, y0), k, h=100, start=20, front=52, spots=[(10, 27, YELLOW, 3.4), (10, 37, BLUE, 3.4)])
    for i, (v, words) in enumerate(((27, "yellow"), (37, "blue"), (52, "front"))):
        u = 11.75 + 0.32 * i
        c.segment(r(20, v), (u, r(0, v)[1]), color="muted", width=0.5)
        c.segment((u, r(0, 0)[1]), (u, r(0, v)[1]), width=0.9, arrow="->")
        c.text((12.6, r(0, v)[1]), words, pos="right", gap=0, size="footnotesize")
    c.segment(r(20, 0), (12.5, r(0, 0)[1]), color="muted", width=0.5)
    c.text((12.6, r(0, 0)[1]), "start", pos="right", gap=0, size="footnotesize")
    c.text((10.78, 0.2), "(c) after", gap=0, size="small")
