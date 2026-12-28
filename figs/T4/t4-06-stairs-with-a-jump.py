"""T4, Chapter 6, Section 5. The top of the staircase, with the last bed before and after the trioxide was taken out."""

from _t4_06 import COOL, CURVE, FOUR, FULL, GREY, RIGHT, bed, beds, curve, figure, mark, page, says, the_map, trioxide, washed, words

H = 3.4
X3 = FOUR[2][3]
S, O = washed(X3)
E4, Y4 = bed(430, 0, S, O)
END = X3 + (1 - X3) * Y4
assert (round(100 * X3, 2), round(E4), round(100 * Y4, 1), round(100 * END, 2)) == (96.84, 441, 98.0, 99.94)


@figure("t4-06-stairs-with-a-jump", size=(FULL, H), kind="graph",
        alt="The top of the map from 95 to 100 percent and from 420 to 480 degrees Celsius. Bed 3 ends on the curve of equilibrium at 459 degrees and 96.8 percent. The gas is cooled to 430 degrees. In grey, bed 4 without washing goes up to the old curve at 434 degrees and 98.2 percent. In colour, bed 4 after the washing goes up to a new curve near the top and ends at 441 degrees and 99.94 percent.")
def way(c):
    page(c, FULL, H)
    at = the_map(c, (1.3, 1.2, 10.6, 7.5), (420, 480), 95, range(420, 481, 10), (95, 96, 97, 98, 99, 100))
    curve(c, at, trioxide, 420, 471.0, CURVE)
    curve(c, at, lambda t: X3 + (1 - X3) * trioxide(t, 1, S, O), 420, 480, RIGHT, dash="dashed")
    t, x, e, y = FOUR[2]
    k = (e - t) / (y - x)
    c.segment(at(e - k * (y - 0.95), 0.95), at(e, y), color=GREY, width=1.8)
    c.path([at(e, y), at(430, y)], color=COOL, width=1.8, arrow="->")
    beds(c, at, FOUR[3:], GREY)
    c.segment(at(430, X3), at(E4, END), color="#B45309", width=2.4)
    for p, ink in ((at(e, y), GREY), (at(FOUR[3][2], FOUR[3][3]), GREY), (at(E4, END), "#B45309")):
        mark(c, *p, ink)
    words(c, at(452, 0)[0], at(0, 0.9595)[1], ["bed 3", "ends here"], pos="left", halo=True, colour=GREY)
    words(c, at(436, 0)[0], at(0, 0.9835)[1], r"without washing: 98.2 \%", pos="right", halo=True, colour=GREY)
    words(c, at(443, 0)[0], at(0, 0.995)[1], r"after the washing: 99.94 \%", pos="right", halo=True, colour="#B45309")
    words(c, 10.8, at(0, 0.9985)[1], ["the curve after", "the washing"], pos="right", colour=RIGHT)
    words(c, 9.35, at(0, 0.962)[1], ["the old curve"], pos="right", halo=True, colour=CURVE)
    says(c, 13.3, 8.2, "computed")
