"""F7, Chapter 10, fig:cmb-problem-ring. Three hydrogen atoms in a triangle and in a line."""

from _f7_10 import DARK, page, polar

from chb.figlib import WIDE, figure


@figure("f7-10-problem-hydrogen-ring", size=(WIDE, 1.5), kind="structure",
        alt="Left three hydrogen atoms at the corners of an equilateral triangle, each joined to the two others. Right three hydrogen atoms in a line. The middle one is joined to both others, and the outer ones only to the middle one.")
def three(c):
    page(c, WIDE, 1.5)
    ring = [polar(1.15, 90 + 120 * k, (2.9, 1.75)) for k in range(3)]
    line = [(6.4 + 1.6 * k, 1.75) for k in range(3)]
    for pts, pairs in ((ring, ((0, 1), (1, 2), (2, 0))), (line, ((0, 1), (1, 2)))):
        for a, b in pairs:
            c.segment(pts[a], pts[b], color="#94A3B8", width=1.8)
        for k, p in enumerate(pts):
            c.circle(p, 0.36, fill="white", color=DARK, width=1.1)
            c.text(p, "H")
            q = polar(1.8, 90 + 120 * k, (2.9, 1.75)) if pts is ring else (p[0], p[1] - 0.65)
            c.text(q, str(k + 1), size="small", color="mutedtext")
