"""S13, Chapter 9, fig:mos-place-the-metal. Cobalt and nickel, each in both places. The still picture of interactive/place-the-metal."""

from _s13_09 import GREY, RED, STRONG, TEAL, on_line, root

from chb.figlib import FULL, figure
from chb.figlib import physics as ph


@figure("s13-09-place-the-metal", size=(FULL, 2.6), panels=2, share=False, aspect="auto", kind="graph",
        alt="Two graphs with one straight line each, over the places 25 to 30. On the left, by the mass, nickel is at 27 and its point is over the line, and cobalt is at 28 and its point is under the line. On the right, cobalt is at 27 and nickel at 28, and both points are on the line.")
def both(wrong, right):
    for c, places, colour, words in ((wrong, {28: 27, 27: 28}, RED, "in the order of the mass"), (right, {27: 27, 28: 28}, TEAL, "cobalt first")):
        ph.plot_frame(c, 25.4, 29.6, 1.18, 1.42, "Z", r"\sqrt{f}", xticks=(26, 27, 28, 29), yticks=(1.2, 1.25, 1.3, 1.35, 1.4))
        c.segment((25.4, on_line(25.4)), (29.6, on_line(29.6)), color=GREY, width=1.2)
        for z, name in ((27, "Co"), (28, "Ni")):
            p = (places[z], root(STRONG[z]))
            c.segment((p[0], on_line(p[0])), p, color=RED, width=1.0, dash="dashed")
            c.point(p, color=colour, r=2.8)
            c.label(p, rf"\mathrm{{{name}}}", pos="above left" if p[1] >= on_line(p[0]) - 0.01 else "below right", size="small", gap=3)
        c.caption = words
