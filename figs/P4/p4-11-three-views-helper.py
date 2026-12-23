"""P4, Chapter 11, fig:hel-three-views. The foam, a molecule of peroxide in a pocket, and the oxygen against the time."""

from _p4_11 import FORMED, FULL, NEW, OLD, cup, frame, lines, math, np, page, tint

from chb.figlib import elements, figure

COLOURS = "real"


@figure("p4-11-three-views-helper", size=(FULL, 2.55), kind="three-views",
        alt="Three pictures. Left, a cup full of white foam. Middle, a large green body with a pocket, and in the pocket a molecule of hydrogen "
            "peroxide with two oxygen and two hydrogen atoms. Right, the oxygen against the time: with the yeast it rises fast and gets "
            "flat, and without it the line stays at zero.")
def views(c):
    page(c, FULL, 2.55)
    for x, words in ((2.0, "what you see"), (6.75, "what the particles do"), (11.3, "what you measure")):
        c.text((x, 6.15), words, pos="center", color="muted")
    for x in (4.15, 9.2):
        c.segment((x, 0.3), (x, 6.3), color="light", width=0.6)
    cup(c, 2.0, 0.9, 2.7, 3.6, 0.18, 0.7, "", seed=5)
    c.text((2.0, 0.45), "foam", pos="center")
    p = (6.7, 2.55)
    body = [(p[0] + 2.0 * math.cos(t) * (1 + 0.05 * math.sin(3 * t)), p[1] + 1.55 * math.sin(t) * (1 + 0.06 * math.cos(4 * t)))
            for t in np.radians(np.linspace(128, 412, 90))]
    hole = [(p[0] + 1.05 * math.cos(t), p[1] + 1.25 + 0.85 * math.sin(t)) for t in np.radians(np.linspace(0, -180, 40))]
    c.path([*body, *hole], closed=True, width=1.1, color=NEW, fill=tint(NEW, 0.75))
    q = (6.7, 3.55)
    for dx, dy, s, r in ((-0.62, 0.3, "H", 0.2), (0.62, 0.3, "H", 0.2), (-0.27, 0.0, "O", 0.3), (0.27, 0.0, "O", 0.3)):
        elements.atom(c, (q[0] + dx, q[1] + dy), s, r=r, show="symbol")
    c.label((6.7, 5.15), "\\mathrm{H_2O_2}", pos="center")
    c.path([(6.7, 4.85), (6.7, 4.15)], arrow="->", width=0.9, color="muted")
    c.text((6.7, 1.75), "enzyme", pos="center", color=NEW)
    f = frame(c, (0, 10), (0, 1), (10.0, 1.1, 12.6, 4.7))
    f.axes("t", "\\text{oxygen}", "", "", xticks=(), yticks=(), over=0.3)
    f.curve(lambda t: 0.9 * (1 - math.exp(-t / 2.6)), 0, 10, color=FORMED)
    c.segment(f(0, 0.012), f(10, 0.02), color=OLD, width=2.0)
    lines(c, *f(6.4, 0.52), "with yeast", pos="center", color=FORMED)
    c.text(f(5.6, 0.1), "without", pos="center", color=OLD)
