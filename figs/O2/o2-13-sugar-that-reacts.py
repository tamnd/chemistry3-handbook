"""O2, Chapter 13, fig:sug-reacts. The open chain gives electrons to copper ions, rings follow, and a locked sugar gives nothing."""

from _o2_13 import GREY, OUT, Flat, Open, arrow, bent, both_ways, group, lock, page, panel, say, tint

from chb.figlib import FULL, figure

H = 2.85
BLUE, RED = "#2F7FB5", "#B4532A"


@figure("o2-13-sugar-that-reacts", size=(FULL, H), aspect="auto", kind="structure",
        alt="Above, a ring of glucose, arrows both ways, and the open chain with CHO. From there an arrow goes to an acid with COOH. Blue copper ions with two plus charges take up electrons at this arrow and become red-brown with one plus charge. Below, a sugar with a closed lock at carbon 1, and an arrow that is crossed out.")
def reacts(c):
    page(c, FULL, H)
    panel(c, 0.05, 2.75, 13.41, 7.15)
    Flat(c, 1.95, 4.8, "glc", "b", 0.95)
    both_ways(c, 4.05, 4.75, 0.7)
    o = Open(c, 6.0, 4.6, 0.95, numbers=(1,))
    arrow(c, (8.35, 4.6), (10.0, 4.6))
    for x, words, colour in ((8.2, "Cu$^{2+}$", BLUE), (10.2, "Cu$^{+}$", RED)):
        c.circle((x, 6.35), 0.42, color=colour, width=0.9, fill=tint(colour, 0.75))
        say(c, x, 6.35, words)
    bent(c, (8.55, 6.05), (9.85, 6.05), -0.75, "ink")
    say(c, 9.2, 4.95, "electrons")
    group(c, (10.9, 4.6), "R", colour=GREY)
    group(c, (11.7, 4.6), "COOH", colour=None)
    c.segment((11.08, 4.6), (11.53, 4.6), color="ink", width=1.0)
    say(c, 1.95, 3.15, "nearly all of it")
    say(c, 6.0, 3.15, "rare, and always made again")
    say(c, 11.6, 3.15, "an acid")
    panel(c, 0.05, 0.08, 13.41, 2.55)
    r = Flat(c, 1.95, 1.3, "glc", "b", 0.7, letters=False, change={1: ("OCH3", "")})
    group(c, r.tip[1, "up"] + (0, 0.14), "OCH3", colour=OUT)
    lock(c, r[1][0] + 0.45, r[1][1] - 0.1, True)
    say(c, 3.45, 1.3, "locked at carbon 1", OUT, "right")
    c.path([(7.4, 1.3), (9.6, 1.3)], color=GREY, width=0.9, arrow="->")
    for d in (-1, 1):
        c.segment((8.3, 1.3 - 0.2 * d), (8.7, 1.3 + 0.2 * d), color=OUT, width=1.8)
    say(c, 10.0, 1.3, "nothing to give", pos="right")
