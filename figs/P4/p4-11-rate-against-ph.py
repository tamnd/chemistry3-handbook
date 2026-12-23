"""P4, Chapter 11, fig:hel-rate-against-ph. The thirteen points of 1907 and the law of three ways."""

from _p4_11 import FULL, K_SEEN, NEW, PH, dots, frame, page, ph_law

from chb.figlib import figure


@figure("p4-11-rate-against-ph", size=(FULL, 2.9), kind="graph",
        alt="The rate constant against the pH from 0 to 10. Seven points lie on the left and in the middle, six on the right. The curve falls from "
            "the left, is flat between pH 3 and pH 6 at about 0.022 per minute, and goes up steeply after pH 7.")
def valley(c):
    page(c, FULL, 2.9)
    f = frame(c, (0, 10), (0, 0.2), (1.5, 1.05, 12.9, 6.6))
    f.axes("\\mathrm{pH}", "k'", "", "1/min", xticks=range(0, 11, 2), yticks=(0, 0.05, 0.1, 0.15, 0.2), over=0.3,
           yticklabels=["0", "0.05", "0.10", "0.15", "0.20"])
    f.curve(ph_law, 0.55, 8.74, color=NEW, n=300)
    dots(c, f, PH, K_SEEN, "ink", 2.0)
    c.text(f(1.35, 0.085), "acid added", pos="right", gap=0, color="muted")
    c.text(f(7.85, 0.12), "weak base added", pos="left", gap=0, color="muted")
    c.text(f(6.93, 0.0245), "pure water", pos="above left", gap=6, color="muted")
