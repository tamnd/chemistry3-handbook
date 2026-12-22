"""F4, Chapter 5, fig:ske-lines-give-h. Corners with one to four lines, and the hydrogens that each one hides."""

from _f4_skel import COUNT, MARK, bonds, page, ray

from chb.figlib import FULL, figure

L = 0.85
SINGLE = ((210,), (210, 330), (210, 330, 90), (210, 330, 60, 120))            # the directions of the lines
FREE = ((30, 90, -30), (60, 120), (270,), ())                                 # and those of the hydrogens
DOUBLE = (None, ((90, 2),), ((90, 2), (210, 1)), ((90, 2), (210, 1), (330, 1)))
FREE_2 = ((), (210, 330), (330,), ())
for some, free in zip(SINGLE, FREE, strict=True):
    assert len(some) + len(free) == 4
for some, free in zip(DOUBLE[1:], FREE_2[1:], strict=True):
    assert sum(n for _, n in some) + len(free) == 4


def corner(c, p, some, free):
    """A carbon as a dot, its lines, and its hydrogens in their own colour."""
    for deg, n in some:
        q = ray(p, deg, L)
        bonds(c, (p, q), [(0, 1, 2, 0) if n == 2 else (0, 1)])
        c.segment(ray(p, deg, L + 0.06), ray(p, deg, L + 0.42), color="muted", dash="dotted", width=1.2)
    for deg in free:
        c.segment(p, ray(p, deg, 0.62 * L), color=COUNT, width=0.9)
        c.label(ray(p, deg, 0.62 * L + 0.2), r"\mathrm{H}", pos="center", color=COUNT)
    c.circle(p, 0.095, n=30, fill=MARK, color="white", width=0.8)


@figure("f4-05-three-lines-one-h", size=(FULL, 2.75), aspect="auto", kind="drawing",
        alt="Four columns with a corner of a skeleton, the hydrogens in a second colour. One line: 3 hydrogens. Two lines: 2. Three "
            "lines: 1. Four lines: 0. The lower row has corners with a double line, which counts as two: with the double line on its own "
            "2 hydrogens, with one line more 1, with two lines more 0.")
def three_lines_one_h(c):
    page(c, FULL, 2.75)
    for k in range(4):
        x = 2.55 + 3.15 * k
        c.text((x, 6.65), r"\strut " + ("1 line" if k == 0 else f"{k + 1} lines"))
        c.text((x, 0.3), rf"\strut {3 - k} H hidden" if k < 3 else r"\strut no H hidden", color=COUNT)
        corner(c, (x, 5.05), [(d, 1) for d in SINGLE[k]], FREE[k])
        if DOUBLE[k]:
            corner(c, (x, 1.75), DOUBLE[k], FREE_2[k])
    c.text((2.55, 1.95), r"\strut a double line", color="mutedtext")
    c.text((2.55, 1.5), r"\strut counts as two", color="mutedtext")
