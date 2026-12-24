"""P6, Chapter 1, fig:thr-three-views. The gauge, the molecules and the count."""

from _p6_01 import FACTOR, FILL, FULL, GREY, MANY, MARK, SMALL, atoms, bead, box, comb, math, page, rect, words

from chb.figlib import figure


@figure("p6-01-three-views", size=(FULL, 2.2), kind="three-views",
        alt="Three panels. Left: a round gauge with its needle at rest. Middle: a box with a dashed line in the "
            "middle and forty molecules, four of them with arrows across the line in both directions. Right: bars "
            "for the number of ways of each split of 100 molecules, highest at 50.")
def f(c):
    page(c, FULL, 2.2)
    c.view(0, 2.54 * FULL, 0.6, 0.6 + 2.54 * 2.2)
    words(c, 2.0, 5.75, "What you see")
    words(c, 6.75, 5.75, "What the molecules do")
    words(c, 11.4, 5.75, "What we count")
    c.circle((2.0, 3.35), 1.55, width=1.4)
    for k in range(11):
        a = math.radians(225 - 27 * k)
        r = 1.15 if k % 5 else 1.0
        c.segment((2.0 + r * math.cos(a), 3.35 + r * math.sin(a)), (2.0 + 1.35 * math.cos(a), 3.35 + 1.35 * math.sin(a)), width=0.9)
    a = math.radians(225 - 27 * 4)
    c.segment((2.0 - 0.3 * math.cos(a), 3.35 - 0.3 * math.sin(a)), (2.0 + 1.1 * math.cos(a), 3.35 + 1.1 * math.sin(a)), color=FACTOR, width=2)
    c.circle((2.0, 3.35), 0.1, fill="ink", layer=MARK)
    words(c, 2.0, 2.45, "pressure", color=GREY)
    words(c, 2.0, 1.2, "The needle stands still.")
    box(c, 4.7, 1.8, 8.8, 4.9)
    c.segment((6.75, 1.8), (6.75, 4.9), color=GREY, dash="dashed", width=0.9)
    places = atoms(3, 40, 4.7, 1.8, 8.8, 4.9, r=0.1, apart=3.2)
    for p in places:
        bead(c, *p, r=0.1)
    near = sorted(places, key=lambda p: abs(p[0] - 6.75))
    moving = [p for p in near if p[0] < 6.75][:2] + [p for p in near if p[0] > 6.75][:2]
    for p in moving:
        s = 1 if p[0] < 6.75 else -1
        c.arrow((p[0] + 0.12 * s, p[1]), (p[0] + 0.85 * s, p[1] + 0.12), color=MANY, width=1.1)
    words(c, 6.75, 1.2, "They cross all the time.")
    x0, y0, top = 9.7, 1.8, comb(100, 50)
    for k in range(30, 71):
        h = 3.0 * comb(100, k) / top
        if h > 0.004:
            x = x0 + (k - 30) * 0.084
            rect(c, x, y0, x + 0.075, y0 + h, color=None, fill=MANY, k=0.25, layer=FILL)
    c.segment((x0 - 0.1, y0), (x0 + 3.55, y0), width=0.9)
    for k in (30, 50, 70):
        words(c, x0 + (k - 30) * 0.084 + 0.04, y0, f"{k}", pos="below", size=SMALL, tick=True)
    words(c, 11.4, 0.95, "molecules on the left", color=GREY)
    words(c, 9.65, 4.4, "ways", pos="right", color=MANY)
