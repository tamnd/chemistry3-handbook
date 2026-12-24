"""O2, Chapter 3, fig:imi-frames. Six frames from ethanal and propan-1-amine to the imine, in weak acid."""

from _o2_03 import FULL, IN, OUT, corner, figure, frame, mark, move, page, sign, step, tag, words

way = step("ethanal-and-propan-1-amine")
H = 3.3


@figure("o2-03-imine-frame-by-frame", size=(FULL, H), aspect="auto", kind="mechanism",
        alt="Six frames. 1: an arrow goes from the lone pair of nitrogen to the carbon atom of ethanal, and one from the C=O bond to oxygen; the "
            "letter A. 2: nitrogen has a plus sign and oxygen a minus sign; grey arrows pass a proton over a water molecule from nitrogen to oxygen. "
            "3: a neutral molecule with OH and N on one carbon atom; oxygen takes a proton from an oxonium ion. 4: the pair of nitrogen comes down "
            "and water leaves; the letter L. 5: the iminium ion with a plus sign on nitrogen; water takes the proton from nitrogen. 6: the imine "
            "with a lone pair on nitrogen, and an oxonium ion.")
def six_frames(c):
    page(c, FULL, H)
    xs, ys, b = (0.35, 4.9, 9.35), (5.9, 2.0), 0.66
    for k in range(1, 7):
        x, y = xs[(k - 1) % 3], ys[(k - 1) // 3]
        _, at = frame(c, way, k, x, y + (0.25 if k in (2, 3) else 0), bond=b, letters=(), traffic=k in (2, 3, 5), h={})
        mark(c, at(5), IN)
        mark(c, at(3), OUT)
        tag(c, x + 0.05, y + 1.75, str(k))
        if k in (1, 4):
            move(c, "A" if k == 1 else "L", x + 0.65, y + 1.75)
        if k % 3:
            sign(c, xs[k % 3] - 0.5, y - 0.1, "<=>", 0.6)
    sign(c, 13.05, 5.8, "<=>", 0.6)
    corner(c, 13.35, 8.3, "acid")
    words(c, 0.2, 0.25, "blue: comes in", IN, "right")
    words(c, 6.73, 0.25, "grey arrows: protons only", "muted")
    words(c, 13.3, 0.25, "brown: goes out", OUT, "left")
