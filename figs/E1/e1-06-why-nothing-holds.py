"""E1, Chapter 6, fig:pan-nothing. An open chain of a protein on the oxide of a steel and on a coat of fluorine."""

from _e1 import page
from _e1_06 import CHAIN, HOLD, MARK, STEEL, atom, chain, oxide, quad, tint, wavy

from chb.figlib import FILL, FULL, figure

FLUOR = "#5A9A12"


@figure("e1-06-why-nothing-holds", size=(FULL, 1.95), kind="particles",
        alt="Left a teal chain with blue dots lies on the oxide of a steel, red and purple ions, and dashed lines tie eight of its dots to the ions. "
            "Right the same chain lies on rows of green balls of fluorine. No line ties it, and an arrow shows that a small push moves it to the side.")
def nothing(c):
    page(c, FULL, 1.95)
    metal = []
    quad(c, 0.1, 0.75, 6.1, 1.15, color=None, fill=tint(STEEL, 0.55), layer=FILL)
    top = oxide(c, 0.1, 6.1, 1.15, 3, 0.15, 0.85, 4, metal=metal)
    ends = [(q, 0.12) for q in top] + [(q, 0.1) for q in metal]
    for x0, on in ((0.2, True), (7.35, False)):
        pts = wavy(x0, x0 + 5.7, 2.62 if on else 2.33, 0.13, 1.6, 0.4)
        places = [(p, "oily" if i % 3 == 2 else "hold") for i, p in enumerate(pts[3::8])]
        chain(c, pts, places, 0.085, 1.9)
        for p, sort in places:
            if on and sort == "hold":
                q, up = min(ends, key=lambda s: (s[0][0] - p[0]) ** 2 + (s[0][1] - p[1]) ** 2)
                c.segment(p, (q[0], q[1] + up), color=HOLD, width=1.2, dash="densely dashed", layer=MARK)
    quad(c, 7.2, 0.75, 13.2, 1.15, color=None, fill=tint(STEEL, 0.55), layer=FILL)
    for j in range(3):
        for i in range(19):
            x = 7.37 + 0.315 * i + 0.157 * (j % 2)
            if x < 13.08:
                atom(c, (x, 1.31 + 0.28 * j), 0.155, FLUOR)
    c.arrow((9.4, 2.95), (11.0, 2.95), color=CHAIN, width=1.4)
    c.text((10.2, 3.4), "a small push moves it", pos="center")
    c.text((3.1, 3.4), "held in many places", pos="center")
    for x, words in ((3.1, "on the oxide of a steel"), (10.2, "on a coat of fluorine")):
        c.text((x, 4.45), words, pos="center")
        c.text((x, 0.35), "pan", pos="center")
