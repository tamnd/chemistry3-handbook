"""B2, Chapter 4, fig:nad-check-which-runs. Four pairs on a scale without numbers."""

from _b2_04 import ELECTRON, Scale, lines, page, say, tray
from chb.figlib import FULL, figure

H = 2.7


@figure("b2-04-check-which-runs", size=(FULL, H), kind="graph",
        alt="An upright arrow with the words more negative at its top. Beside it four rungs. From the top: A, a little below it B, further down C, "
            "and D at the bottom.")
def draw(c):
    page(c, FULL, H)
    s = Scale(0.7, 5.9, 0, 0.5)
    c.arrow((2.2, 0.4), (2.2, 6.3), color="muted", width=0.9)
    lines(c, 2.0, 6.1, ("more", "negative"), "left", "mutedtext")
    for name, e in (("A", 0), ("B", 0.1), ("C", 0.33), ("D", 0.5)):
        c.segment((3.4, s(e)), (8.6, s(e)), color=ELECTRON, width=2.2)
        say(c, 9.0, s(e), r"\textbf{" + name + "}", "right")
        tray(c, 4.6, s(e) + 0.27, False, True, 0.22, "")
        tray(c, 7.4, s(e) + 0.27, True, True, 0.22, "")
    say(c, 4.6, 6.6, "empty", color="mutedtext")
    say(c, 7.4, 6.6, "full", color="mutedtext")
