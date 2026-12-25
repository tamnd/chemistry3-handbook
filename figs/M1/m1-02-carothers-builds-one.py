"""M1, Chapter 2, fig:gnt-build. An acid with two ends and an alcohol with two ends grow to a chain by ordinary esters."""

from _m1_02 import CHAIN, END, FULL, GREY, SMALL, bold, figure, frame, page, say, tint

ACID, ALCOHOL = SMALL, CHAIN


def part(c, x, y, kind, left, right):
    """One piece: a box for its middle, with its two ends. left and right say whether the end is still free."""
    ink = ACID if kind == "a" else ALCOHOL
    frame(c, x, y - 0.3, x + 1.0, y + 0.3, ink, tint(ink, 0.8), 1.1)
    end = "acid" if kind == "a" else "alcohol"
    for free, at, s in ((left, x, -1), (right, x + 1.0, 1)):
        if free:
            c.segment((at, y), (at + 0.3 * s, y), color=ink, width=1.3)
            c.circle((at + 0.42 * s, y), 0.13, n=18, color=END, fill=END, width=0.6)
    return end


@figure("m1-02-carothers-builds-one", size=(FULL, 2.75), aspect="auto", kind="mechanism",
        alt="Three rows. First: an acid with two free ends and an alcohol with two free ends, side by side. Second: the two are tied by one ester bond, a molecule of water has left, and two ends are free. Third: a chain of eight pieces with seven ester "
            "bonds and again two free ends.")
def build(c):
    page(c, FULL, 2.75)
    say(c, 0.1, 6.5, bold("two pieces, four free ends"), pos="right")
    part(c, 4.1, 5.6, "a", True, True)
    part(c, 7.6, 5.6, "b", True, True)
    say(c, 6.35, 5.6, "$+$", size="small")
    say(c, 3.3, 5.6, "an acid", pos="left", color=ACID)
    say(c, 9.4, 5.6, "an alcohol", pos="right", color=ALCOHOL)
    say(c, 0.1, 4.6, bold("one ester bond, two free ends"), pos="right")
    part(c, 4.9, 3.7, "a", True, False)
    part(c, 6.5, 3.7, "b", False, True)
    c.segment((5.9, 3.7), (6.5, 3.7), color="ink", width=2.4)
    say(c, 6.2, 4.12, "ester", color=GREY)
    say(c, 8.3, 3.7, "$+\\;\\mathrm{H}_2\\mathrm{O}$", pos="right", color=GREY)
    say(c, 0.1, 2.7, bold("eight pieces, two free ends"), pos="right")
    for k in range(8):
        x = 0.75 + 1.56 * k
        part(c, x, 1.75, "ab"[k % 2], k == 0, k == 7)
        if k < 7:
            c.segment((x + 1.0, 1.75), (x + 1.56, 1.75), color="ink", width=2.4)
    say(c, 6.73, 0.7, "The red ends can go on. Each new bond is one that every chemist knew.", color=GREY)
