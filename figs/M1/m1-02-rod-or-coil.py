"""M1, Chapter 2, fig:gnt-rod-or-coil. The space that a rod and a coil sweep when the molecule gets twice as long."""

from _m1_03 import coil

from _m1_02 import CHAIN, FULL, GREY, SMALL, SOFT, bold, figure, frame, page, say, tint


@figure("m1-02-rod-or-coil", size=(FULL, 2.75), aspect="auto", kind="particles",
        alt="Two panels. Left: a rod in a dashed circle and a rod of twice the length in a circle twice as wide; the viscosity number for each gram grows four times. Right: a coil in a circle and a coil of twice the length in a circle only half as wide "
            "again; the number grows 1.4 to 1.7 times.")
def rods(c):
    page(c, FULL, 2.75)
    for x, ink, words, factor in ((0.1, SMALL, "a stiff rod", "$[\\eta]$ grows 4 times"), (6.85, CHAIN, "a loose coil", "$[\\eta]$ grows 1.4 to 1.7 times")):
        frame(c, x, 0.9, x + 6.5, 6.85, SOFT)
        say(c, x + 0.3, 6.4, bold(words), pos="right", color=ink)
        say(c, x + 3.25, 1.25, factor, color=ink)
        say(c, x + 1.35, 1.82, "length 1", color=GREY)
        say(c, x + 4.45, 1.82, "length 2", color=GREY)
    for x, r in ((1.45, 0.85), (4.5, 1.7)):
        c.circle((x, 4.05), r, n=60, color=GREY, fill=tint(SMALL, 0.93), width=0.9, dash="dashed")
        c.segment((x - 0.94 * r, 4.05 - 0.34 * r), (x + 0.94 * r, 4.05 + 0.34 * r), color=SMALL, width=3.0)
    for x, r in ((8.2, 0.8), (11.25, 1.18)):
        c.circle((x, 4.05), r, n=60, color=GREY, fill=tint(CHAIN, 0.93), width=0.9, dash="dashed")
    coil(c, 8.2, 4.05, 0.74, 3, CHAIN, 1.6, 110)
    coil(c, 11.25, 4.05, 1.12, 5, CHAIN, 1.6, 220)
    say(c, 6.75, 0.45, "Twice the length, and each gram has half as many molecules.", color=GREY)
