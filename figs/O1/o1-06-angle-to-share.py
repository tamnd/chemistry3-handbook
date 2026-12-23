"""O1, Chapter 6, fig:mir-angle-share. The share of the right-turning hand against the angle, both compared with the pure hand."""

from _o1_06 import LIGHT, ONE, OTHER, grey, page, words

from chb.figlib import FULL, figure, physics


def share(e):
    return (100 + e) / 2


@figure("o1-06-angle-to-share", size=(FULL, 2.7), aspect="auto", kind="graph",
        alt="A straight line from the angle -100 percent and the share 0 to the angle +100 percent and the share 100 percent. At the angle zero the share "
            "is 50 percent. At +80 percent it is 90 percent.")
def angle_share(c):
    page(c, FULL, 2.7)
    f = physics.Frame(c, (-100, 100), (0, 100), box=(1.5, 1.2, 9.3, 6.1))
    f.axes("", "", "", "", xticks=(-100, -50, 0, 50, 100), yticks=(0, 25, 50, 75, 100))
    c.segment(tuple(f(-100, 0)), tuple(f(100, 100)), color=ONE, width=2.0)
    for e, text, side in ((-100, "only the other hand", "right"), (0, "the racemate", "right"), (80, "", "right"), (100, "one pure hand", "right")):
        p = f(e, share(e))
        c.circle(tuple(p), 0.1, n=30, fill=OTHER if e < 0 else LIGHT, color="ink", width=0.7)
        if text and e < 100:
            c.text((p[0] + (0.75 if e < 0 else 0.25), p[1] + (0.2 if e < 0 else -0.12)), r"\strut " + text, pos=side, gap=0)
        elif text:
            c.text((p[0] + 0.25, p[1]), r"\strut " + text, pos=side, gap=0)
    a, b = f(80, 0), f(80, share(80))
    left = f(-100, share(80))
    c.path([tuple(a), tuple(b), tuple(left)], color=LIGHT, width=1.2, dash="dashed")
    c.text((9.6, 4.9), r"\strut angle 80 \%:", color=LIGHT, pos="right", gap=0)
    c.text((9.6, 4.4), r"\strut 90 \% and 10 \%", color=LIGHT, pos="right", gap=0)
    assert share(80) == 90 and share(0) == 50
    words(c, 5.4, 0.35, r"angle of the sample, in \% of the pure hand")
    grey(c, 0.15, 6.6, r"share of the right-turning hand, in \%", pos="right")
