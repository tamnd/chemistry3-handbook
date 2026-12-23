"""A2, Chapter 8, fig:cpl-error-own. The wrong count of the lines of a CH2 group, struck out, and the right one."""

from _a2_08 import FULL, GREY, OUT, PROTON, RIGHT, STRUT, UP, WRONG, bars, cross, figure, hook, listener, neighbour, page


@figure("a2-08-error-own-hydrogens", size=(FULL, 2.75), aspect="auto", kind="story",
        alt="Two pictures of an ethyl group. Left, struck out, the two hydrogens of the CH2 group are counted, and the signal gets two lines. Right, the three hydrogens next door are counted, "
            "and the signal gets four lines and the area 2.")
def error(c):
    page(c, FULL, 2.75)
    for x0, good in ((0.1, False), (6.95, True)):
        ink = "ink" if good else OUT
        c.rounded_rect(x0, 0.05, x0 + 6.4, 6.9, 0.15, color=GREY, width=0.8, fill="white")
        a, b = (x0 + 1.5, 5.0), (x0 + 3.6, 5.0)
        c.segment(a, b, color=ink, width=1.8)
        for p, qs in ((a, ((x0 + 0.7, 5.85), (x0 + 0.7, 4.15))), (b, ((x0 + 3.6, 6.15), (x0 + 4.65, 5.55), (x0 + 4.4, 4.05)))):
            for q in qs:
                c.segment(p, q, color=ink, width=1.3)
            c.circle(p, 0.34, color=ink, fill="white", width=1.2)
            c.text(p, STRUT + "C", color=ink)
            for k, q in enumerate(qs):
                if p is a:
                    listener(c, *q, 0.25, PROTON if good else OUT)
                elif good:
                    neighbour(c, *q, k != 1, 0.25)
                else:
                    c.circle(q, 0.25, color=OUT, fill="white", width=1.0)
        c.text((x0 + 0.25, 3.3), STRUT + ("three next door: four lines" if good else "two of its own: two lines"), color=UP if good else OUT, pos="right", gap=0)
        c.segment((x0 + 0.6, 0.75), (x0 + 4.4, 0.75), color=ink, width=0.7)
        heights = (1, 3, 3, 1) if good else (1, 1)
        bars(c, x0 + 2.5 - 0.35 * (len(heights) - 1), 0.7, 0.75, heights, 1.9, PROTON if good else OUT, 3.0)
        if good:
            c.text((x0 + 4.4, 2.3), STRUT + "area 2:", pos="right", gap=0, color=PROTON)
            c.text((x0 + 4.4, 1.85), STRUT + "two here", pos="right", gap=0, color=PROTON)
            hook(c, x0 + 5.9, 6.35, 0.24, RIGHT, 2.4)
        else:
            c.segment((x0 + 0.3, 0.45), (x0 + 5.6, 6.5), color=OUT, width=1.6)
            cross(c, x0 + 5.95, 6.4, 0.2, WRONG, 2.2)
