"""O2, Chapter 3, fig:imi-bent-straight. 11-cis-retinal and all-trans-retinal. The two come from the records retinal and retinal-11-cis."""

from _o2_03 import FILL, FULL, OUT, dye, figure, general, mark, page, tint, words

H = 2.1


@figure("o2-03-retinal-bent-and-straight", size=(FULL, H), aspect="auto", kind="structure",
        alt="Two skeletal formulas of retinal, each with a ring on the left, a chain with four double bonds and a C=O at the right end. The double bond "
            "between the carbon atoms 11 and 12 is in colour. Left: the chain has a bend at this bond and goes down. Right: the chain is stretched.")
def bent_and_straight(c):
    page(c, FULL, H)
    for form, x, t, spots in ((True, 3.15, "11-*cis*", ((0, 0.34), (0.3, -0.2))), (False, 9.9, "all-*trans*", ((0, 0.34), (0.05, -0.36)))):
        d, at = general(c, dye(form), x, 2.95, bond=0.6, middle=True)
        a, b = at(14), at(15)
        c.segment(tuple(a), tuple(b), color=tint("accent", 0.72), width=11, layer=FILL)
        mark(c, at(19), OUT, 0.25)
        for n, p, s in ((11, a, spots[0]), (12, b, spots[1])):
            words(c, p[0] + s[0], p[1] + s[1], str(n), "accent")
        head, tail = t.replace("*", "|").split("|")[:2]
        words(c, x, 0.4, head + r"\emph{" + tail + "}")
