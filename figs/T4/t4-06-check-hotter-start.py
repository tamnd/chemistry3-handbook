"""T4, Chapter 6, check of Section 4. Three lines from 450 °C, and one of them is right."""

from _t4_06 import CURVE, FOUR, FULL, GREY, STEP, bed, beds, curve, figure, mark, page, says, the_map, trioxide, words

H = 3.0


@figure("t4-06-check-hotter-start", size=(FULL, H), kind="graph",
        alt="The map of conversion against temperature. A dashed line from 420 degrees to the curve at 615 degrees is the bed of before. Three lines start at 450 degrees. A is steeper and meets the curve at a higher conversion, near 75 percent. B is parallel to the dashed line and meets the curve at a lower conversion, near 60 percent. C leans much more and meets the curve near 40 percent.")
def way(c):
    page(c, FULL, H)
    at = the_map(c, (1.3, 1.2, 11.6, 6.5))
    curve(c, at, trioxide, 400, 700)
    beds(c, at, [FOUR[0]], GREY)
    e, x = bed(450)
    assert (round(e), round(100 * x)) == (630, 60)
    for name, t, ink in (("A", 585, STEP), ("B", e, STEP), ("C", 691, STEP)):
        y = trioxide(t)
        c.segment(at(450, 0), at(t, y), color=ink, width=1.8)
        p = at(t, y)
        words(c, p[0] + 0.25, p[1] + 0.2, name, halo=True, pos="right", colour=ink)
    mark(c, *at(450, 0), STEP)
    words(c, at(484, 0)[0], at(0, 0.24)[1], "from 420 °C", halo=True, pos="left", colour=GREY)
    says(c, 13.3, 7.15, "computed")
