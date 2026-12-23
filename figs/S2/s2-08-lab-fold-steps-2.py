"""S2, Chapter 8, fig:six-lab-fold-steps-2. Steps 4 to 6 of the lab: draw, hands in the lap, open."""

from _s2 import CM, FLOOR, INK, PEOPLE, WALL, Art, box, ground, hand, number, page, person, spline, table, tube
from _s2_08 import PAPER, PAPER_EDGE, RED, cut_star, ray, scissors, wedge

from chb.figlib import FULL, MAIN, figure

COLOURS = "real"


@figure("s2-08-lab-fold-steps-2", size=(FULL, 2.6), kind="drawing",
        alt="Three pictures. Four: Mai draws a red line on the folded paper. Five: Mai sits at one end of the table with her hands in her "
            "lap. On the other side of the table the grandfather holds the point of the paper with one hand and cuts with the scissors, away "
            "from this hand. Six: Mai holds the open paper star with six arms. The scissors are gone.")
def lab_fold_steps_2(c):
    page(c, FULL, 2.6)
    h = CM * 2.6 - 0.05
    b4, b5, b6 = (0.05, 0.05, 3.75, h), (4.0, 0.05, 9.7, h), (9.95, 0.05, 13.41, h)
    for b in (b4, b5, b6):
        ground(c, *b, floor=1.6, wall=WALL, under=FLOOR)
    # step 4: draw
    m = person(c, "mai", (1.9, 0.9), 0.62, left=(-0.75, 2.5), right=(0.75, 2.75), look=(0.0, -1.0), legs=False)
    table(c, 0.25, 3.6, 2.6, 0.9, leg=0.35)
    p = Art(c, (0.95, 2.0), 1.0)
    p.shape(wedge(1.75, 0, 26), PAPER, PAPER_EDGE, 1.3)
    p.stroke([ray(0.75, 0), ray(1.68, 24)], RED, 2.2)
    m.shape(tube([(0.75, 2.75), (0.55, 2.0)], 0.14), "#F2B93B", INK, 0.9)
    hand(m, "mai", (0.75, 2.72))
    hand(m, "mai", (-0.9, 2.1))
    # step 5: the grown-up cuts
    x = b5[0]
    s = Art(c)
    for u, w in ((x + 1.05, 0.62),):
        s.shape(box(u - w, 1.25, u + w, 1.5, 0.08), "#D2A067", INK, 1.2)
        for v in (u - w + 0.15, u + w - 0.35):
            s.shape(box(v, 0.45, v + 0.2, 1.25, 0.03), "#D2A067", INK, 1.1)
    for who, u, k, lo in (("mai", x + 1.05, 0.62, 0.42),):
        for q in (-0.42, 0.42):
            s.shape(tube([(u + q * k, 1.6), (u + q * k * 1.1, lo + 0.3)], 0.62 * k, 0.55 * k), PEOPLE[who]["legs"])
            s.shape(spline([(u + q * k * 1.1 - 0.36 * k, lo), (u + q * k * 1.1 - 0.34 * k, lo + 0.3 * k), (u + q * k * 1.1, lo + 0.42 * k), (u + q * k * 1.1 + 0.34 * k, lo + 0.3 * k), (u + q * k * 1.1 + 0.36 * k, lo)]), PEOPLE[who]["shoe"])
    person(c, "mai", (x + 1.05, 0.55), 0.62, left=(-0.3, 1.75), right=(0.3, 1.75), look=(0.9, -0.4), legs=False)
    g = person(c, "grandfather", (x + 3.55, 0.45), 0.6, left=None, right=(1.45, 2.35), look=(0.9, -1.0), legs=False)
    table(c, x + 2.0, x + 5.55, 2.35, 0.75, leg=0.4)
    p = Art(c, (x + 3.95, 2.45))
    p.shape(wedge(1.95, 30, 58), PAPER, PAPER_EDGE, 1.3)
    p.stroke([ray(0.95, 30), ray(1.88, 57)], RED, 2.2)
    scissors(Art(c, (x + 4.66, 2.62), 0.55, -14))
    g.shape(tube([(-0.72, 3.62), (-0.85, 2.5), (0.42, 2.45)], 0.5, 0.42), PEOPLE["grandfather"]["top"])
    hand(g, "grandfather", (0.45, 2.45))
    hand(g, "grandfather", (1.32, 2.2))
    # step 6: open it
    m = person(c, "mai", (b6[0] + 1.73, 0.5), 0.62, left=(-1.25, 2.55), right=(1.25, 2.55), mood="o", look=(0.0, -1.0))
    t = Art(c, (b6[0] + 1.73, 1.9), 1.12)
    t.shape(cut_star(0.4, 1.0), PAPER, PAPER_EDGE, 1.5)
    for k in range(12):
        t.stroke([(0, 0), ray(1.0 if k % 2 == 0 else 0.4, 90 + 30 * k)], "#B9C4D4", 0.8)
    hand(m, "mai", (-1.25, 2.6))
    hand(m, "mai", (1.25, 2.6))
    for n, b in ((4, b4), (5, b5), (6, b6)):
        c.path(box(*b, 0.3), closed=True, color="#C9B99C", width=1.0, layer=MAIN)
        number(c, (b[0] + 0.5, b[3] - 0.5), n)
