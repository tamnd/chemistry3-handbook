"""F6, Chapter 11, fig:irb-check-lead. The lead of a thorium mineral between common lead and the end of the thorium road."""

from _f6_11 import FULL, GREEN, GREY, INK, RED, SLIP, bold, figure, page, say, scale


@figure("f6-11-check-lead", size=(FULL, 1.6), aspect="auto", kind="graph",
        alt="A scale of atomic weight from 206 to 208. Marked are: 206, the end of the road from radium; 207.2, common lead; 207.77, the lead of the mineral; and 208, the end of the road from thorium.")
def check(c):
    page(c, FULL, 1.6)
    x = scale(c, 1.2, 12.4, 1.2, 206, 208, (206, 206.5, 207, 207.5, 208))
    for m, h, words, col in ((206, 2.0, ["end of the road", "from radium"], RED), (207.2, 2.0, ["common lead", "207.2"], INK), (207.77, 3.2, ["lead of the mineral", bold("207.77")], SLIP), (208, 2.0, ["end of the road", "from thorium"], GREEN)):
        c.circle((x(m), 1.2), 0.11, n=30, color=col, fill=col)
        c.segment((x(m), 1.3), (x(m), h - 0.05), color=col, width=0.9)
        say(c, x(m), h + 0.6, words, color=col)
    say(c, 6.8, 0.25, "atomic weight", color=GREY)
